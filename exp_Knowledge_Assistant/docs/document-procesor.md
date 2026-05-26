Patent Document Processor
A sophisticated document processing system designed for patent analysis, featuring multiple processing strategies, database integration, and flexible storage options. Built with LlamaIndex and Weaviate, it provides robust document handling capabilities.
🚀 Features

Multiple processing strategies:

Sentence Window Processing
Sentence-based Splitting
Simple Chunking
Default Processing


Configurable processing parameters
Automatic document deduplication
Database and file system storage
Telemetry and debugging support
Context-aware document extraction

📋 Prerequisites

Python 3.8+
Weaviate instance
OpenAI API key
Phoenix API key (optional for telemetry)

🔧 Installation

Clone the repository:

bashCopygit clone [your-repository-url]
cd [repository-name]

Install required packages:

bashCopypip install python-dotenv llama-index weaviate-client openai phoenix-api

Set up environment variables in .env:

envCopyOPENAI_API_KEY=your_openai_api_key
PHOENIX_API_KEY=your_phoenix_api_key  # Optional for telemetry
💻 Usage
Basic Setup
pythonCopyfrom document_processor import DocumentProcessor, ProcessorConfig
from services.weaviate_client import WeaviateClient
from services.embedding_service import EmbeddingService
from services.document_service import DocumentService

# Configure the processor
config = ProcessorConfig(
    input_dir="/path/to/documents",
    window_size=3,
    chunk_size=256,
    max_context_length=128000,
    model_name="gpt-4o-mini"
)

# Initialize processor
processor = DocumentProcessor(
    weaviate_client=WeaviateClient(),
    embedding_service=EmbeddingService(),
    document_service=DocumentService(),
    config=config
)

# Process documents using a specific strategy
processor.process_data(strategy="Sentence_Window")
Processing Strategies
The system supports four distinct processing strategies:

Sentence Window (SENTENCE_WINDOW)

Creates context windows around sentences
Ideal for maintaining contextual relationships
Configurable window size


Sentence Splitter (SENTENCE_SPLITTER)

Splits text while preserving sentence integrity
Best for natural language processing tasks
Maintains semantic coherence


Simple Chunking (SIMPLE_CHUNKING)

Basic text chunking approach
Efficient for large documents
Direct database storage


Default (DEFAULT)

Standard processing method
Balanced approach for general use



pythonCopy# Examples using different strategies
processor.process_data(strategy="Sentence_Window")
processor.process_data(strategy="Sentence_Splitter")
processor.process_data(strategy="Simple_Chunking")
processor.process_data(strategy="Default")
⚙️ Configuration
Use ProcessorConfig to customize processing behavior:
pythonCopyconfig = ProcessorConfig(
    input_dir="/path/to/documents",    # Input directory path
    window_size=3,                     # Context window size
    chunk_size=256,                    # Text chunk size
    max_context_length=128000,         # Maximum context length
    persist_dir_base="./documents/base_index",
    persist_dir_sentence="./documents/sentence_index",
    model_name="gpt-4o-mini"
)
🏗️ Architecture
The system consists of three main components:

Processing Strategies

Implemented as enum-based strategy pattern
Each strategy optimized for different use cases
Extensible for custom strategies


Storage System

Dual storage support (database and file system)
Automatic deduplication
Persistent storage management


Service Integration

Weaviate database integration
Embedding service integration
Document service coordination



📊 Telemetry
The system includes comprehensive logging and tracing:
pythonCopy# Logging configuration
logging.basicConfig(stream=sys.stdout, level=logging.INFO)

# Phoenix integration
os.environ["PHOENIX_CLIENT_HEADERS"] = f"api_key={PHOENIX_API_KEY}"
os.environ["PHOENIX_COLLECTOR_ENDPOINT"] = "https://app.phoenix.arize.com"
🔍 API Reference
DocumentProcessor
pythonCopyclass DocumentProcessor:
    def __init__(
        self,
        weaviate_client: WeaviateClient,
        embedding_service: EmbeddingService,
        document_service: DocumentService,
        config: Optional[ProcessorConfig] = None
    )
    
    def process_data(self, strategy: str) -> None
ProcessorConfig
pythonCopy@dataclass
class ProcessorConfig:
    input_dir: str = "/path/to/documents"
    window_size: int = 3
    chunk_size: int = 256
    max_context_length: int = 128000
    persist_dir_base: str = "./documents/base_index"
    persist_dir_sentence: str = "./documents/sentence_index"
    model_name: str = "gpt-4o-mini"
🛣️ Roadmap

 Add support for additional file formats
 Implement parallel processing
 Add custom strategy support
 Enhance error recovery
 Add progress tracking
 Implement backup and restore

🔬 Performance Optimization

Configure chunk size based on document type
Adjust window size for optimal context
Use appropriate strategy for document size
Monitor and adjust max context length
Optimize database queries

🤝 Contributing
Contributions are welcome! Please follow these steps:

Fork the repository
Create your feature branch (git checkout -b feature/AmazingFeature)
Commit your changes (git commit -m 'Add some AmazingFeature')
Push to the branch (git push origin feature/AmazingFeature)
Open a Pull Request

📝 License
[Your chosen license]
🙏 Acknowledgments

LlamaIndex team
Weaviate team
OpenAI