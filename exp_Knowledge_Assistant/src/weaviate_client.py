# from llama_index.core import Document, SimpleDirectoryReader
from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.vector_stores.weaviate import WeaviateVectorStore
from IPython.display import Markdown, display
import weaviate
import weaviate.classes as wvc
import logging
import sys
import weaviate.classes.query as wq
#from weaviate import Client
#weaviate.WeaviateClient
from weaviate.embedded import EmbeddedOptions
client = weaviate.connect_to_local()


class WeaviateClient:
    def __init__(self, url: str = None, use_embedded: bool = False):
        logging.basicConfig(stream=sys.stdout, level=logging.INFO)
        logging.getLogger().addHandler(logging.StreamHandler(stream=sys.stdout))
        if use_embedded:
            # self.client.close()
            print("Why are you here")
            self.client = weaviate.connect_to_embedded(
                hostname="127.0.0.1",
                port=8079,
                grpc_port=50051,
                version="1.24.1",
                # additional_env_vars={
                #     "ENABLE_MODULES": "backup-filesystem",
                #     "PERSISTENCE_DATA_PATH": "./data" }
                
            )
            print("Why are you here")
                #     #headers: Optional[Dict[str, str]] = None,
                #     #additional_config: Optional[AdditionalConfig] = None,
                  #  version: str: = "latest"
                #     #persistence_data_path: Optional[str] = None,
                #     #binary_path: Optional[str] = None,
                #    # environment_variables: Optional[Dict[str, str]] = None,
        else:
            # self.client = Client(url)
            print("I am in the local db LOOP")
            self.client = weaviate.connect_to_local()
            print("I am connected top the locxal dh WOW")

                
        if not self.client.is_ready():
                raise ConnectionError("Failed to connect to Weaviate")
        
        
            
        # self.client.close()
        print("I got before connect")
        self.client.connect()
            #self.client.close()
        # self._setup_schema()
        # self.client.close()
    
    def close_connection(self):
        self.client.close()
       
    def _setup_schema(self):

        # Define a schema with metadata
       
            # patent_collection = client.collections.get("PatentDocuments")
        # schema = {
        #     "class": "PatentDocuments",
        #     "description": "A collection of patent documents with metadata",
        #     "vectorizer": "none",  # Using external embeddings (your model)
        #     "properties": [
        #         {"name": "document_text", "dataType": ["text"]},
        #         {"name": "embedding", "dataType": ["number[]"]},  # Store LLM embeddings
        #         {"name": "metadata", "dataType": ["text"]},  # Store metadata from extractor
        #     ],
        # }
        # # self.client.schema.create_class(schema)
        # # Check if schema exists, otherwise create it
        # if not self.client.collections.exists("PatentDocuments"):
        #     self.client.collections.create(schema)

        # we are  using the default schema for now for futur look at https://weaviate.io/developers/weaviate/concepts/data#data-schema 
        # self.client.collections.delete("patents")
        # patents = self.client.collections.create(
        #         name="patents",
        #         #vectorizer_config="text-embedding-ada-002",    # Set the vectorizer to "text2vec-openai" to use the OpenAI API for vector-related operations
        #         #generative_config=wvc.config.Configure.Generative.cohere(),             # Set the generative module to "generative-cohere" to use the Cohere API for RAG
        #         properties=[
        #             # wvc.config.Property(
        #             #     name="patents",
        #             #     data_type=wvc.config.DataType.TEXT,
        #             # ),
        #             wvc.config.Property(
        #                 name="metadata",
        #                 data_type=wvc.config.DataType.TEXT,
        #             ),
        #             wvc.config.Property(
        #                 name="text",
        #                 data_type=wvc.config.DataType.TEXT,
        #             )
        #         ]
        #     )
        print("I got acollection in a Schema made")




        # class_obj = {
        #     "class": "Patent",
        #     "vectorizer": "text-embedding-ada-002",
        #     "properties": [
        #         {"name": "text", "dataType": ["text"]},
        #        # {"name": "metadata", "dataType": ["map"]}
        #         {"name": "metadata", "dataType": ["object"]}
        #     ]
        # }
        # # if not self.client.schema.exists("Document"):
        # #     self.client.schema.create_class(class_obj)
        # if not self.client.schema.contains({"class": "Document"}):  # Changed exists to contains
        #     self.client.schema.create(class_obj)  # Changed create_class to create


    

    # def connect_to_embedded(
    #     hostname: str = "127.0.0.1",
    #     port: int = 8079,
    #     grpc_port: int = 50050,
    #     #headers: Optional[Dict[str, str]] = None,
    #     #additional_config: Optional[AdditionalConfig] = None,
    #     version: str = "latest",
    #     #persistence_data_path: Optional[str] = None,
    #     #binary_path: Optional[str] = None,
    #    # environment_variables: Optional[Dict[str, str]] = None,
    # ) -> WeaviateClient:
        
        """
        Connect to an embedded Weaviate instance.

        This method handles automatically connecting to Weaviate but not automatically closing the connection. Once you are done with the client
        you should call `client.close()` to close the connection and free up resources. Alternatively, you can use the client as a context manager
        in a `with` statement, which will automatically close the connection when the context is exited. See the examples below for details.

        See [the docs](https://weaviate.io/developers/weaviate/installation/embedded#embedded-options) for more details.

        Arguments:
            `hostname`
                The hostname to use for the underlying REST & GraphQL API calls.
            `port`
                The port to use for the underlying REST and GraphQL API calls.
            `grpc_port`
                The port to use for the underlying gRPC API.
            `headers`
                Additional headers to include in the requests, e.g. API keys for Cloud vectorization.
            `additional_config`
                This includes many additional, rarely used config options. use wvc.init.AdditionalConfig() to configure.
            `version`
                Weaviate version to be used for the embedded instance.
            `persistence_data_path`
                Directory where the files making up the database are stored.
                When the XDG_DATA_HOME env variable is set, the default value is: `XDG_DATA_HOME/weaviate/`
                Otherwise it is: `~/.local/share/weaviate`
            `binary_path`
                Directory where to download the binary. If deleted, the client will download the binary again.
                When the XDG_CACHE_HOME env variable is set, the default value is: `XDG_CACHE_HOME/weaviate-embedded/`
                Otherwise it is: `~/.cache/weaviate-embedded`
            `environment_variables`
                Additional environment variables to be passed to the embedded instance for configuration.

        Returns
            `weaviate.WeaviateClient`
                The client connected to the embedded instance with the required parameters set appropriately.

        Examples:
            >>> import weaviate
            >>> client = weaviate.connect_to_embedded(
            ...     port=8080,
            ...     grpc_port=50051,
            ... )
            >>> client.is_ready()
            True
            >>> client.close() # Close the connection when you are done with it.
            ################## With Context Manager #############################
            >>> import weaviate
            >>> with weaviate.connect_to_embedded(
            ...     port=8080,
            ...     grpc_port=50051,
            ... ) as client:
            ...     client.is_ready()
            True
            >>> # The connection is automatically closed when the context is exited.
        """
        # options = EmbeddedOptions(
        #     hostname=hostname,
        #     port=port,
        #     grpc_port=grpc_port,
        #     version=version,
        #     additional_env_vars=environment_variables,
        # )
        # if persistence_data_path is not None:
        #     options.persistence_data_path = persistence_data_path
        # if binary_path is not None:
        #     options.binary_path = binary_path
        # client = WeaviateClient(
        #     embedded_options=options,
        #     additional_headers=headers,
        #     additional_config=additional_config,
        # )
        # return __connect(client)