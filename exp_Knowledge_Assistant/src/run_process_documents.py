from services.weaviate_client import WeaviateClient
from services.embedding_service import EmbeddingService
from services.document_service import DocumentService
from processors.document_processor import DocumentProcessor
from processors.query_engine import QueryEngine



if __name__ == "__main__":
    use_embedded = False  # Set to False to use standalone Weaviate
    weaviate_client = WeaviateClient(url="http://localhost:8080", use_embedded=use_embedded)
    embedding_service = EmbeddingService(api_key="your-api-key")
    document_service = DocumentService(directory="/Users/vdhawan/env/bin/projects/ip_aidone/document_processor/Input")
    
    # processor = DocumentProcessor(weaviate_client, embedding_service, document_service)
    # load_strategy = "Simple_Chunking"
    # index =  processor.process_data(load_strategy)

   
   
    query_engine = QueryEngine(weaviate_client, embedding_service, document_service)
    selected_strategy = "Sentence_Window"
    response = query_engine.process_query(
        question="What is the Voice Application Agent",
        strategy =selected_strategy
        )
    
    print("---------")
    print("Response from: ",selected_strategy)
    print("---------")
    print(response)
    print("---------")



    # if __name__ == "__main__":
#     weaviate_client = WeaviateClient(use_embedded=True) # No need for URL
#     embedding_service = EmbeddingService(api_key="your-api-key")
#     document_service = DocumentService(directory="/Users/vdhawan/env/bin/projects/ip_aidone/document_processor/Input")
#     processor = DocumentProcessor(weaviate_client, embedding_service, document_service)
    
#     doc_count = processor.process_batch()
#     print(f"Processed {doc_count} documents successfully.")

    # print(f"Processed {ref_doc_info} documents successfully.")


    # print(f"Processed the documents successfully.")


  
    #print(f"Processed {doc_count} documents successfully.")