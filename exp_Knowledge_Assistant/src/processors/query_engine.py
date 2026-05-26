"""
Query Engine Module for Patent Analysis

This module implements a flexible query engine for patent document analysis using
different retrieval strategies. It supports multiple query approaches including
sentence window analysis, basic retrieval, and simple chunking.

Key components:
- QueryStrategy: Enum defining available query strategies
- QueryConfig: Configuration dataclass for engine parameters
- QueryEngine: Main engine class implementing the query logic
"""

import logging
from dataclasses import dataclass
from typing import List, Optional, Dict, Any
from enum import Enum
import os
from dotenv import load_dotenv
from llama_index.core import (
    Document,
    VectorStoreIndex,
    StorageContext,
    PromptTemplate,
    Settings,
    load_index_from_storage,
)
from llama_index.core.postprocessor import MetadataReplacementPostProcessor
from llama_index.vector_stores.weaviate import WeaviateVectorStore
from llama_index.core.callbacks import LlamaDebugHandler, CallbackManager
from llama_index.llms.anthropic import Anthropic

class QueryStrategy(Enum):
    """
    Enumeration of available query strategies.
    
    Strategies:
        SENTENCE_WINDOW: Analyzes text using surrounding sentence context
        BASIC_RETRIEVAL: Simple document retrieval without special processing
        SIMPLE_CHUNKING: Splits text into chunks for analysis (loads from database)
        FINAL_RESPONSE: Combines results from all strategies
    """

    SENTENCE_WINDOW = "Sentence_Window"
    BASIC_RETRIEVAL = "Basic_Retrieval"
    SIMPLE_CHUNKING = "Simple_Chunking"
    FINAL_RESPONSE = "Final_Response"
    
    @classmethod
    def from_string(cls, strategy_str: str) -> 'QueryStrategy':
        """Convert string to QueryStrategy enum.
        
        Args:
            strategy_str: Strategy name as string
            
        Returns:
            QueryStrategy enum value
        """
        try:
            return cls(strategy_str)
        except ValueError:
            raise ValueError(f"Invalid strategy: {strategy_str}. Valid strategies are: {[e.value for e in cls]}")

@dataclass
class QueryConfig:
    """
    Configuration parameters for the QueryEngine.
    Attributes:
        similarity_top_k: Number of top similar documents to retrieve
        chunk_size: Size of text chunks for processing
        chunk_overlap: Overlap between consecutive chunks
        sentence_window_persist_dir: Directory for sentence window index storage
        base_persist_dir: Directory for base index storage
        model_name: Name of the LLM model to use
        verbose: Enable detailed logging
    """
    similarity_top_k: int = 5
    chunk_size: int = 256
    chunk_overlap: int = 10
    sentence_window_persist_dir: str = "./documents/sentence_index"
    base_persist_dir: str = "./documents/base_index"
    model_name: str = "claude-3-5-sonnet-20241022"
    verbose: bool = True

class QueryEngine:
    """
    Main query engine for document analysis.
    
    This class implements different strategies for querying patent documents,
    including sentence window analysis, basic retrieval, and chunking approaches.
    It can also combine results from multiple strategies for comprehensive analysis.
    """
    
    def __init__(
        self,
        weaviate_client,
        embedding_service,
        document_service,
        config: Optional[QueryConfig] = None
    ):
        """
        Initialize the QueryEngine with necessary services and configuration.
        
        Args:
            weaviate_client: Client for vector database operations
            embedding_service: Service for text embeddings
            document_service: Service for document processing
            config: Optional configuration parameters
        """
        load_dotenv()
        self.config = config or QueryConfig()
        self._initialize_services(weaviate_client, embedding_service, document_service)
        self._setup_logging_and_tracing()
        self._initialize_llm_settings()
        
    def process_query(self, question: str, strategy: str = "Sentence_Window") -> str:
        """
        Process a query using the specified strategy.
        This is the main entry point for query processing. It converts the
        strategy string to an enum and routes the query to appropriate handler.
        Args:
            question: The query text
            strategy: Name of strategy to use (defaults to "Sentence_Window")  
        Returns:
            Query response as string 
        Raises:
            ValueError: If strategy is invalid
            Exception: For other processing errors
        """

        # Convert string to enum
        strategy_enum = QueryStrategy.from_string(strategy)     

        try:
            if strategy_enum == QueryStrategy.FINAL_RESPONSE:
                return self._process_final_response(question, strategy_enum)
            return self._execute_strategy(question, strategy_enum)
        except Exception as e:
            logging.error(f"Error processing query: {str(e)}")
            raise

    def _execute_strategy(self, question: str, strategy: QueryStrategy) -> str:
        """
        Execute a specific query strategy.
        Maps the strategy to corresponding query method and executes it.
        Args:
            question: Query text
            strategy: Strategy enum value
        Returns:
            Query response
        Raises:
            ValueError: If strategy is not supported
        """
        strategy_map = {
            QueryStrategy.SENTENCE_WINDOW: self._query_with_sentence_window,
            QueryStrategy.BASIC_RETRIEVAL: self._query_with_basic_retrieval,
            QueryStrategy.SIMPLE_CHUNKING: self._query_with_simple_chunking
        }
        
        if strategy not in strategy_map:
            raise ValueError(f"Unsupported strategy: {strategy}")
            
        return strategy_map[strategy](question, strategy)

    def _process_final_response(self, question: str, strategy: QueryStrategy) -> str:
        """
        Process and combine responses from all strategies.
        Executes all available strategies and synthesizes their results into
        a comprehensive response.
        Args:
            question: Query text
            strategy: Strategy being used (for logging)
        Returns:
            Combined response from all strategies
        """
        responses = [
            self._query_with_simple_chunking(question, strategy),
            self._query_with_sentence_window(question, strategy),
            self._query_with_basic_retrieval(question, strategy)
        ]
        
        combined_documents = [Document(text=str(response)) for response in responses]
        final_index = VectorStoreIndex.from_documents(combined_documents)
        query_engine = final_index.as_query_engine()
        
        summary_prompt = self._generate_summary_prompt(question)
        return query_engine.query(summary_prompt)

    def _query_with_sentence_window(self, question: str, strategy: QueryStrategy) -> str:
        """
        Execute query using sentence window strategy.
        Uses surrounding sentences as context for better understanding.
        Args:
            question: Query text
            strategy: Strategy being used (for logging)    
        Returns:
            Query response
        """
        sc_retrieved = StorageContext.from_defaults(persist_dir=self.config.sentence_window_persist_dir)
        retrieved_index = load_index_from_storage(sc_retrieved)
        
        query_engine = retrieved_index.as_query_engine(
            similarity_top_k=self.config.similarity_top_k,
            text_qa_template=self.text_qa_template,
            verbose=self.config.verbose,
            node_postprocessors=[
                MetadataReplacementPostProcessor(target_metadata_key="window")
            ]
        )
        
        return query_engine.query(question)

    def _query_with_basic_retrieval(self, question: str, strategy: QueryStrategy) -> str:
        """
        Execute query using basic retrieval strategy.
        Simple document retrieval without special processing.
        Args:
            question: Query text
            strategy: Strategy being used (for logging)
        Returns:
            Query response
        """
        sc_retrieved = StorageContext.from_defaults(persist_dir=self.config.base_persist_dir)
        retrieved_index = load_index_from_storage(sc_retrieved)
        
        query_engine = retrieved_index.as_query_engine(
            similarity_top_k=self.config.similarity_top_k,
            verbose=self.config.verbose
        )
        
        return query_engine.query(question)

    def _query_with_simple_chunking(self, question: str, strategy: QueryStrategy) -> str:
        """
        Execute query using simple chunking strategy.
        Splits text into chunks for analysis. 
        Args:
            question: Query text
            strategy: Strategy being used (for logging)
        Returns:
            Query response
        """
        retrieved_index = VectorStoreIndex.from_vector_store(self.vector_store)
        query_engine = retrieved_index.as_query_engine(
            similarity_top_k=self.config.similarity_top_k,
            verbose=self.config.verbose
        )
        
        return query_engine.query(question)

    def _generate_summary_prompt(self, question: str) -> str:
        """
        Generate summary prompt for final response.
        Args:
            question: Original query text  
        Returns:
            Formatted prompt for summarizing multiple responses
        """
        return (
            "You are provided with multiple responses generated from different prompting strategies. "
            "Please synthesize the key points from these responses and provide a comprehensive summary "
            f"to the original question: {question}"
        )
    
    def _initialize_services(self, weaviate_client, embedding_service, document_service):
        """
        Initialize core services and components.
        Sets up vector store and related services.
        """
        self.weaviate_client = weaviate_client
        self.embedding_service = embedding_service
        self.document_service = document_service
        self.embed_model = self.embedding_service.model
        
        # Initialize vector store
        self.vector_store = WeaviateVectorStore(
            weaviate_client=self.weaviate_client.client,
            index_name="LlamaIndex"
        )
        self.storage_context = StorageContext.from_defaults(vector_store=self.vector_store)

    def _setup_logging_and_tracing(self):
        """
        Configure logging and tracing settings.
        Sets up LlamaDebugHandler and Phoenix tracing if available.
        """
        self.llama_debug = LlamaDebugHandler(print_trace_on_end=True)
        self.callback_manager = CallbackManager([self.llama_debug])
        
        # Phoenix tracer configuration
        phoenix_api_key = os.getenv("PHOENIX_API_KEY")
        if not phoenix_api_key:
            logging.warning("PHOENIX_API_KEY not found in environment variables")
            return
            
        os.environ["PHOENIX_CLIENT_HEADERS"] = f"api_key={phoenix_api_key}"
        os.environ["PHOENIX_COLLECTOR_ENDPOINT"] = "https://app.phoenix.arize.com"
        self.tracer_provider = self._register_phoenix_tracer()

    def _initialize_llm_settings(self):
        """
        Initialize LLM and related settings.
        Sets up the language model and prompt template.
        """
        self.llm = Anthropic(model=self.config.model_name)
        Settings.llm = self.llm
        self.text_qa_template = PromptTemplate(template=self._get_prompt_template())

    @staticmethod
    def _register_phoenix_tracer():
        """
        Register the Phoenix tracer for monitoring.
        Returns:
            Tracer provider or None if registration fails
        """
        try:
            from phoenix.otel import register
            return register(project_name="my-test-LLamaIndex-App")
        except ImportError:
            logging.warning("Phoenix tracer registration failed: phoenix.otel not available")
            return None

    @staticmethod
    def _get_prompt_template() -> str:
        """
        Get the prompt template for query processing.
        Returns:
            Template string for patent analysis queries
        """
        return """
        You are an expert patent analyst. Analyze the patent claims provided in the context.
        Focus on:
        - Independent vs dependent claims
        - Claim elements and limitations
        - Claim scope and breadth
        - Key terms and their interpretations
        - Potential claim vulnerabilities
        
        Context information is below.
        ---------------------
        {context_str}
        ---------------------
        
        Using both the context information and your own knowledge, answer the question: {query_str}
        """

        """Register the Phoenix tracer."""
        try:
            from phoenix.otel import register
            return register(project_name="my-test-LLamaIndex-App")
        except ImportError:
            logging.warning("Phoenix tracer registration failed: phoenix.otel not available")
            return None
    
    
