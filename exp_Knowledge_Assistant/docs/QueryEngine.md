Patent Analysis Query Engine
A sophisticated document analysis system designed for patent processing, featuring multiple query strategies and flexible configuration options. Built with LlamaIndex and Weaviate, it supports comprehensive patent document analysis through various retrieval approaches.
🚀 Features

Multiple query strategies:

Sentence Window Analysis
Basic Document Retrieval
Simple Chunking
Combined Response Analysis


Configurable processing parameters
Patent-specific analysis capabilities
Integration with Anthropic's Claude model
Telemetry and debugging support
Flexible storage contexts

📋 Prerequisites

Python 3.8+
Weaviate instance
Anthropic API key
Phoenix API key (optional for telemetry)

🔧 Installation

Clone the repository:

bashCopygit clone [your-repository-url]
cd [repository-name]

Install required packages:

bashCopypip install python-dotenv llama-index weaviate-client anthropic phoenix-api

Set up environment variables in .env:

envCopyANTHROPIC_API_KEY=your_anthropic_api_key
PHOENIX_API_KEY=your_phoenix_api_key  # Optional for telemetry
💻 Usage
Basic Setup
pythonCopyfrom query_engine import QueryEngine, QueryConfig
from services.weaviate_client import WeaviateClient
from services.embedding_service import EmbeddingService
from services.document_service import DocumentService

# Configure the engine
config = QueryConfig(
    similarity_top_k=5,
    chunk_size=256,
    chunk_overlap=10,
    model_name="claude-3-5-sonnet-20241022"
)

# Initialize services
engine = QueryEngine(
    weaviate_client=WeaviateClient(),
    embedding_service=EmbeddingService(),
    document_service=DocumentService(),
    config=config
)

# Process a query using different strategies
response = engine.process_query(
    question="What are the independent claims in this patent?",
    strategy="Sentence_Window"
)
Query Strategies
The engine supports four distinct query strategies:

Sentence Window (SENTENCE_WINDOW)

Analyzes text using surrounding sentence context
Best for understanding claim relationships


Basic Retrieval (BASIC_RETRIEVAL)

Simple document retrieval without special processing
Suitable for straightforward queries


Simple Chunking (SIMPLE_CHUNKING)

Splits text into chunks for analysis
Efficient for large documents


Final Response (FINAL_RESPONSE)

Combines results from all strategies
Provides comprehensive analysis



pythonCopy# Example using different strategies
sentence_analysis = engine.process_query(question, strategy="Sentence_Window")
basic_analysis = engine.process_query(question, strategy="Basic_Retrieval")
chunked_analysis = engine.process_query(question, strategy="Simple_Chunking")
comprehensive = engine.process_query(question, strategy="Final_Response")
⚙️ Configuration
Use QueryConfig to customize engine behavior:
pythonCopyconfig = QueryConfig(
    similarity_top_k=5,              # Number of similar docs to retrieve
    chunk_size=256,                  # Size of text chunks
    chunk_overlap=10,                # Overlap between chunks
    sentence_window_persist_dir="./documents/sentence_index",
    base_persist_dir="./documents/base_index",
    model_name="claude-3-5-sonnet-20241022",
    verbose=True
)
🏗️ Architecture
The system consists of three main components:

Query Strategies

Implemented as enum-based strategy pattern
Each strategy optimized for different analysis needs


Configuration System

Dataclass-based configuration
Flexible parameter adjustment


Core Engine

Strategy execution
Service management
Response processing



📊 Telemetry
Telemetry is handled through Phoenix integration:
pythonCopy# Automatically configured when PHOENIX_API_KEY is present
os.environ["PHOENIX_CLIENT_HEADERS"] = f"api_key={PHOENIX_API_KEY}"
os.environ["PHOENIX_COLLECTOR_ENDPOINT"] = "https://app.phoenix.arize.com"
🔍 API Reference
QueryEngine
pythonCopyclass QueryEngine:
    def __init__(
        self,
        weaviate_client,
        embedding_service,
        document_service,
        config: Optional[QueryConfig] = None
    )
    
    def process_query(
        self,
        question: str,
        strategy: str = "Sentence_Window"
    ) -> str
QueryConfig
pythonCopy@dataclass
class QueryConfig:
    similarity_top_k: int = 5
    chunk_size: int = 256
    chunk_overlap: int = 10
    sentence_window_persist_dir: str = "./documents/sentence_index"
    base_persist_dir: str = "./documents/base_index"
    model_name: str = "claude-3-5-sonnet-20241022"
    verbose: bool = True
🛣️ Roadmap

 Add support for additional LLM providers
 Implement caching for query results
 Add batch processing capabilities
 Enhance error handling and recovery
 Add support for custom prompt templates
 Implement result validation and verification