"""
Document Processing Module for Patent Analysis System

This module handles document processing with multiple chunking strategies,
database integration, and file system storage. It supports various text
splitting approaches and avoids redundant processing of documents.

Version: 0.10 (2025-02-17)
"""

import logging
import sys
import os
from dataclasses import dataclass
from typing import List, Optional, Any, Dict
from enum import Enum
from pathlib import Path
from dotenv import load_dotenv

from llama_index.core import (
    Document,
    VectorStoreIndex,
    StorageContext,
    ServiceContext,
    Settings,
    SimpleDirectoryReader,
    load_index_from_storage
)
from llama_index.core.node_parser import (
    SentenceSplitter,
    TokenTextSplitter,
    SentenceWindowNodeParser
)
from llama_index.core.extractors import DocumentContextExtractor
from llama_index.core.storage.docstore.simple_docstore import SimpleDocumentStore
from llama_index.vector_stores.weaviate import WeaviateVectorStore
from llama_index.core.callbacks import LlamaDebugHandler, CallbackManager
from llama_index.llms.openai import OpenAI

from services.weaviate_client import WeaviateClient
from services.embedding_service import EmbeddingService
from services.document_service import DocumentService

class ProcessingStrategy(Enum):
    """
    Enumeration of available document processing strategies.
    
    Strategies:
        SENTENCE_WINDOW: Uses surrounding sentences as context
        SENTENCE_SPLITTER: Splits text while maintaining sentence integrity
        SIMPLE_CHUNKING: Basic text chunking approach
        DEFAULT: Default processing method
    """
    SENTENCE_WINDOW = "Sentence_Window"
    SENTENCE_SPLITTER = "Sentence_Splitter"
    SIMPLE_CHUNKING = "Simple_Chunking"
    DEFAULT = "Default"
    

    @classmethod
    def from_string(cls, strategy_str: str) -> 'ProcessingStrategy':
        """Convert string to ProcessingStrategy enum value."""
        try:
            return cls(strategy_str)
        except ValueError:
            raise ValueError(
                f"Invalid strategy: {strategy_str}. "
                f"Valid strategies are: {[e.value for e in cls]}"
            )

@dataclass
class ProcessorConfig:
    """
    Configuration parameters for document processing.
    
    Attributes:
        input_dir: Directory containing input documents
        window_size: Number of context sentences for window strategy
        chunk_size: Size of text chunks for processing
        max_context_length: Maximum context length for extraction
        persist_dir_base: Base directory for persistent storage
        persist_dir_sentence: Directory for sentence index storage
        model_name: Name of the LLM model to use
    """
    input_dir: str = "/Users/vdhawan/env/bin/projects/ip_aidone/document_processor/Input"
    window_size: int = 3
    chunk_size: int = 256
    max_context_length: int = 128000
    persist_dir_base: str = "./documents/base_index"
    persist_dir_sentence: str = "./documents/sentence_index"
    model_name: str = "gpt-4o-mini"

class DocumentProcessor:
    """
    Main document processor for patent analysis system.
    
    Handles document loading, processing, and storage using various strategies.
    Supports both database and file system storage with deduplication.
    """
    
    def __init__(
        self,
        weaviate_client: WeaviateClient,
        embedding_service: EmbeddingService,
        document_service: DocumentService,
        config: Optional[ProcessorConfig] = None
    ):
        """Initialize the DocumentProcessor with services and configuration."""
        load_dotenv()
        self.config = config or ProcessorConfig()
        self._initialize_services(weaviate_client, embedding_service, document_service)
        self._setup_logging_and_tracing()
        self._initialize_llm_settings()
    
    
    def process_data(self, strategy: str) -> None:
        print("debug "+strategy) 
        """
        Process documents using the specified strategy.
        Args:
            strategy: Processing strategy to use 
        Raises:
            ValueError: If strategy is invalid
            FileNotFoundError: If input directory doesn't exist
        """
        self._setup_instrumentation()
        documents = self._load_input_documents()
        # Convert string to enum
        strategy_enum = ProcessingStrategy.from_string(strategy)
        
        for doc in documents:
            file_name = doc.metadata.get('file_name', '')
            if self._is_file_loaded(file_name):
                logging.info(f"File: {file_name} already exists in the database")
            else:
                logging.info(f"File: {file_name} is new. Loading to database")
                self._process_document(doc, strategy)
        
        self.weaviate_client.close_connection()

    def _process_document(self, document: Document, strategy: str) -> None:
        """Process a single document using the specified strategy."""
        strategy_enum = ProcessingStrategy.from_string(strategy)
        print("++++++")
        print(strategy_enum)
        print("++++++")
        strategy_map = {
            ProcessingStrategy.SENTENCE_WINDOW: self._load_with_sentence_window,
            ProcessingStrategy.SENTENCE_SPLITTER: self._load_with_sentence_splitter,
            ProcessingStrategy.SIMPLE_CHUNKING: self._load_with_simple_chunking,
        }
        
        processor = strategy_map.get(strategy_enum)
        if not processor:
            raise ValueError(f"Unsupported strategy: {strategy}")
            
        processor(document)

    def _load_with_sentence_window(self, document: Document) -> None:
        """
        Process document using sentence window strategy.
        
        Creates context windows around sentences for better understanding.
        """
        parser = SentenceWindowNodeParser.from_defaults(
            window_size=self.config.window_size,
            window_metadata_key="window",
            original_text_metadata_key="original_text"
        )
        
        nodes = parser.get_nodes_from_documents([document])
        print(nodes[1])
        

        # index = VectorStoreIndex(
        #     nodes=nodes,
        #     llm=Settings.llm,
        #     embed_model=self.embed_model,
        #     # service_context=context
        # )
        
        # index.storage_context.persist(persist_dir=self.config.persist_dir_sentence)

    def _load_with_sentence_splitter(self, document: Document) -> None:
        """
        Process document using sentence splitter strategy.
        
        Maintains sentence integrity while splitting text.
        """
       
        parser = SentenceSplitter()
        nodes = parser.get_nodes_from_documents([document])
        
        print("debug +++++++++")  
        print(nodes[1])
        print("debug +++++++++")

        index = VectorStoreIndex(
            nodes=nodes,
            llm=Settings.llm,
            embed_model=self.embed_model,
        )
       
        index.storage_context.persist(persist_dir=self.config.persist_dir_base)

    def _load_with_simple_chunking(self, document: Document) -> None:
        """
        Process document using simple chunking strategy.
        
        Basic text chunking with database storage.

        MAY NEED TO MODIFY THIS TO USE THE NEW STORAGE CONTEXT style
        """ 
        
        self.storage_context.docstore.add_documents([document])
        
        index = VectorStoreIndex.from_documents(
            documents=[document],
            storage_context=self.storage_context,
            embed_model=self.embed_model,
            # transformations=[self.text_splitter, self.context_extractor] - need to debug this and get it right
            transformations=[self.text_splitter]
        )

        print("debug +++++++++")
        print(index)
        print("debug +++++++++")

    def _is_file_loaded(self, file_name: str) -> bool:
        """
        Check if a file has already been processed and stored.
        
        Args:
            file_name: Name of the file to check
            
        Returns:
            bool: True if file exists in database
        """
        try:
            collection = self.weaviate_client.client.collections.get("LlamaIndex")
            response = collection.aggregate.over_all(
                filters=Filter.by_property(name="file_name").like(file_name),
                total_count=True
            )
            return response.total_count > 0
        except Exception as e:
            logging.error(f"Database check failed: {str(e)}")
            return False

    def _initialize_services(
        self,
        weaviate_client: WeaviateClient,
        embedding_service: EmbeddingService,
        document_service: DocumentService
    ) -> None:
        """Initialize core services and components."""
        self.weaviate_client = weaviate_client
        self.embedding_service = embedding_service
        self.document_service = document_service
        self.embed_model = embedding_service.model
        
        self.docstore = SimpleDocumentStore()
        self.vector_store = WeaviateVectorStore(
            weaviate_client=weaviate_client.client,
            index_name="LlamaIndex"
        )
        
        self.storage_context = StorageContext.from_defaults(
            vector_store=self.vector_store,
            docstore=self.docstore
        )
        # need to mod this to _load_with_simple_chunking
        self.text_splitter    = TokenTextSplitter(separator=" ", chunk_size=256, chunk_overlap=10)
        self._setup_context_extractor()
        


    def _setup_context_extractor(self) -> None:
        """Configure the document context extractor."""
        self.context_extractor = DocumentContextExtractor(
            docstore=self.docstore,
            max_context_length=self.config.max_context_length,
            llm=Settings.llm,
            oversized_document_strategy="warn",
            max_output_tokens=100,
            key="context",
            prompt=DocumentContextExtractor.SUCCINCT_CONTEXT_PROMPT,
            show_progress=True
        )

    def _setup_logging_and_tracing(self) -> None:
        """Configure logging and tracing settings."""
        logging.basicConfig(stream=sys.stdout, level=logging.INFO)
        self.llama_debug = LlamaDebugHandler(print_trace_on_end=True)
        self.callback_manager = CallbackManager([self.llama_debug])
        
        self._setup_phoenix_tracing()

    def _setup_phoenix_tracing(self) -> None:
        """Configure Phoenix tracing if available."""
        phoenix_api_key = os.getenv("PHOENIX_API_KEY")
        if not phoenix_api_key:
            logging.warning("PHOENIX_API_KEY not found")
            return
            
        os.environ["PHOENIX_CLIENT_HEADERS"] = f"api_key={phoenix_api_key}"
        os.environ["PHOENIX_COLLECTOR_ENDPOINT"] = "https://app.phoenix.arize.com"
        
        try:
            from phoenix.otel import register
            self.tracer_provider = register(project_name="my-test-LLamaIndex-App")
        except ImportError:
            logging.warning("Phoenix tracing unavailable")
            self.tracer_provider = None

    def _initialize_llm_settings(self) -> None:
        """Initialize LLM settings."""
        semantic_llm = OpenAI(model=self.config.model_name)
        Settings.llm = semantic_llm

    def _setup_instrumentation(self) -> None:
        """Set up LlamaIndex instrumentation."""
        if self.tracer_provider:
            from openinference.instrumentation.llama_index import LlamaIndexInstrumentor
            LlamaIndexInstrumentor().instrument(tracer_provider=self.tracer_provider)

    def _load_input_documents(self) -> List[Document]:
        """Load documents from input directory."""
        if not os.path.exists(self.config.input_dir):
            raise FileNotFoundError(f"Input directory not found: {self.config.input_dir}")
            
        reader = SimpleDirectoryReader(self.config.input_dir)
        return reader.load_data()



# import logging
# import sys
# import os
# import json
# from dotenv import load_dotenv
# from services.weaviate_client   import WeaviateClient
# from weaviate.classes.query     import Filter
# from services.embedding_service import EmbeddingService
# from services.document_service  import DocumentService
# from llama_index.core.postprocessor import MetadataReplacementPostProcessor
# from llama_index.core           import Document,VectorStoreIndex, StorageContext, ServiceContext, Settings, SimpleDirectoryReader,load_index_from_storage
# from llama_index.core.vector_stores import MetadataFilters, ExactMatchFilter, FilterOperator, FilterCondition
# from llama_index.core.node_parser   import TokenTextSplitter, SentenceSplitter, SemanticSplitterNodeParser, SentenceWindowNodeParser,HierarchicalNodeParser, get_leaf_nodes
# from llama_index.core.schema import QueryBundle
# from llama_index.llms.openai    import OpenAI
# from llama_index.llms.anthropic import Anthropic
# from llama_index.core.extractors import DocumentContextExtractor
# from llama_index.core.storage.docstore.simple_docstore import (SimpleDocumentStore)
# from llama_index.core.schema import MetadataMode
# from llama_index.core.postprocessor import MetadataReplacementPostProcessor
# from llama_index.core.llms      import MockLLM
# from llama_index.vector_stores.weaviate     import WeaviateVectorStore
# from llama_index.core.callbacks             import LlamaDebugHandler, CallbackManager
# from llama_index.core.response.pprint_utils import pprint_source_node
# from IPython.display    import Markdown, display
# from phoenix.otel       import register
# from openinference.instrumentation.llama_index import LlamaIndexInstrumentor
# load_dotenv()

# class DocumentProcessor:
#     def __init__(self, weaviate_client: WeaviateClient, embedding_service: EmbeddingService, document_service: DocumentService):
#         self.weaviate_client    = weaviate_client
#         self.embedding_service  = embedding_service
#         self.document_service   = document_service
#         # no API key needed as its in the environment and we are using the openai model
#         # Semantic_llm  are used for extracting context from each embedding
#         semantic_llm            = OpenAI(model="gpt-4o-mini")
#         # Semantic_llm           = Anthropic(model="claude-3-5-sonnet-20241022", api_key=anthropic_api_key)       
#         # tokenizer              = Anthropic().tokenizer
#         # Settings.tokenizer     = Semantic_llm.tokenizer 
#         # Semantic_llm           = MockLLM(max_tokens=256)
#         Settings.llm            = semantic_llm 
#         self.embed_model        = self.embedding_service.model
#         self.docstore           = SimpleDocumentStore()
#         # create Weaviate storage context
#         self.vector_store       = WeaviateVectorStore(  weaviate_client=self.weaviate_client.client, index_name="LlamaIndex")    
#         # self.storage_context  = StorageContext.from_defaults(vector_store=self.vector_store) - old
#         # trying this 
#         # self.text_splitter    = TokenTextSplitter(separator=" ", chunk_size=256, chunk_overlap=10)
#         self.context_extractor  = DocumentContextExtractor(
#                                 # these 2 are mandatory
#                                 docstore            = self.docstore,
#                                 max_context_length  = 128000,
#                                 # below are optional
#                                 llm                 = Settings.llm ,  # default to Settings.llm
#                                 oversized_document_strategy="warn",
#                                 max_output_tokens   = 100,
#                                 key                 = "context",
#                                 prompt              = DocumentContextExtractor.SUCCINCT_CONTEXT_PROMPT,
#                                 show_progress       = True
#                         )
#         # new storage context moved it down here added   docstore=self.docstore 
#         self.storage_context    = StorageContext.from_defaults(vector_store=self.vector_store, docstore=self.docstore)

#         # logging.basicConfig(level=logging.DEBUG)
#         logging.basicConfig(stream=sys.stdout, level=logging.INFO)
#         self.llama_debug                            = LlamaDebugHandler(print_trace_on_end=True)
#         self.callback_manager                       = CallbackManager([self.llama_debug]) 
#         # configure the Phoenix tracer
#         PHOENIX_API_KEY                             = os.getenv("PHOENIX_API_KEY")
#         os.environ["PHOENIX_CLIENT_HEADERS"]        = f"api_key={PHOENIX_API_KEY}"
#         os.environ["PHOENIX_COLLECTOR_ENDPOINT"]    = "https://app.phoenix.arize.com"
#         self.tracer_provider                        = register(project_name = "my-test-LLamaIndex-App",) 
    
#     def process_data(self, strategy='Sentence_Window'):
#         # Initialize LlamaIndex instrumentation
#         LlamaIndexInstrumentor().instrument(tracer_provider=self.tracer_provider)
#         # Set up and load documents
#         input_dir = "/Users/vdhawan/env/bin/projects/ip_aidone/document_processor/Input"
#         reader = SimpleDirectoryReader(input_dir)
#         documents = reader.load_data()
#         # print("---------")
#         # print("---------")
#         # print("length of doc: "+ str(len(documents)))
#         # print("---------")
#         # print(documents)
#         # print(documents[0])
#         # print("---------")
#         # print("---------")
#         # Create a dictionary mapping filenames to documents for easier lookup
#         doc_map = {doc.metadata.get('file_name', ''): doc for doc in documents}
        
#         # Process each document
#         for file_name, document in doc_map.items():
#             if self.check_if_file_loaded(file_name):
#                 print(f"File: {file_name} already exists in database")
#                 self.load_document_based_on_strategy(document, strategy)

#             else:
#                 print(f"File: {file_name} is new. Loading to database")
#                 self.load_document_based_on_strategy(document, strategy)
        
#         # Clean up
#         self.weaviate_client.close_connection()

#     def load_document_based_on_strategy(self, document, strategy):
#             if strategy == 'Sentence_Window':
#                 self.load_with_sentence_window_to_file(document)
#             elif strategy == 'Sentence_Splitter':
#                 self.load_with_sentence_splitter_to_file(document)
#             elif strategy == 'Simple_Chunking':
#                 self.load_with_simple_chunking_to_db(document)
#             else:
#                 self.load_new_document(document)

#     def load_with_sentence_splitter_to_file(self, document):
#         # In general, this class tries to keep sentences and paragraphs together. Therefore compared to the original TokenTextSplitter, 
#         # there are less likely to be hanging sentences or parts of sentences at the end of the node chunk.
#         # Parameters:
#         # Name	Type	Description	Default
#         # chunk_size	int	The token chunk size for each chunk.	1024
#         # chunk_overlap	int	The token overlap of each chunk when splitting.	200

#         base_node_parser = SentenceSplitter()
#         base_nodes = base_node_parser.get_nodes_from_documents([document])
#         ctx_base = ServiceContext.from_defaults(llm=Settings.llm , embed_model=self.embed_model, node_parser=base_node_parser)
#         base_index = VectorStoreIndex(
#                             nodes=base_nodes, 
#                             llm=Settings.llm,
#                             embed_model=self.embed_model,
#                             )
#         base_index.storage_context.persist(persist_dir="./base_index")
    
#     def load_with_sentence_window_to_file(self, document):
#         # Sentence window node parser.
#         # Splits a document into Nodes, with each node being a sentence. 
#         # Each node contains a window from the surrounding sentences in the metadata.
#         # window_size:The number of sentences on each side of a sentence to capture.
       

#         sentence_node_parser = SentenceWindowNodeParser.from_defaults(
#                     window_size=3,
#                     window_metadata_key="window",
#                     original_text_metadata_key="original_text"
#             )
        
#         nodes = sentence_node_parser.get_nodes_from_documents([document])
#         ctx_sentence = ServiceContext.from_defaults(llm=Settings.llm , embed_model=self.embed_model, node_parser=sentence_node_parser)
#         sentence_window_index = VectorStoreIndex(
#                             nodes=nodes, 
#                             llm=Settings.llm,
#                             embed_model=self.embed_model,
#                             )
#         sentence_window_index.storage_context.persist(persist_dir="./sentence_index")
#         return
#         retrieved_sentence_index = load_index_from_storage  (SC_retrieved_sentence)
#         retrieved_base_index = load_index_from_storage      (SC_retrieved_base) 
        
#     def load_with_simple_chunking_to_db(self, document):

#         # Implement the logic for loading with Token_Chunking strategy to the database
#         # Add the document to the document store for persistence
#         self.storage_context.docstore.add_documents(document)
#         # Create a vector store index from the documents with:
#         # - Custom storage context
#         # - Specified embedding model
#         # - Text splitting and context extraction transformations
#         index = VectorStoreIndex.from_documents(
#             documents       = document,
#             storage_context = self.storage_context,
#             embed_model     = self.embed_model,
#             transformations = [self.text_splitter, self.context_extractor],
#         )
#         return True
    
#     def check_if_file_loaded(self, file_name):
#         # This function checks if a file has already been processed and stored in the database
#         # Purpose: Avoid redundant processing and save costs on embeddings
#         try:
#             # Get the "LlamaIndex" collection from Weaviate database
#             dbCollection = self.weaviate_client.client.collections.get("LlamaIndex") 
#             # Query the collection to count documents matching the file name
#             # Uses an aggregate query with a filter to check if the file exists
#             response = dbCollection.aggregate.over_all(
#                 filters     = Filter.by_property(name="file_name").like(file_name),
#                 total_count = True
#             )
            
#             # Return True if at least one matching document is found
#             return response.total_count > 0

#         except Exception as e:
#             # Log any errors that occur during the database query
#             print(f"Error: {e}")
#             return False
     
#     # helper function to print the nodes in a readable format
#     @staticmethod
#     def custom_serializer(obj):
#         if hasattr(obj, '__dict__'):
#             return obj.__dict__
#         return str(obj)  # Fallback to string representation
    