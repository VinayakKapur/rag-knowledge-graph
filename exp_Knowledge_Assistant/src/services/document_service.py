# from llama_index.core import Document, SimpleDirectoryReader
# from llama_index.core import Settings
# from typing import List
# from llama_index.core import VectorStoreIndex, StorageContext
# from llama_index.core.node_parser import TokenTextSplitter
# from llama_index.core.storage.docstore.simple_docstore import (
#     SimpleDocumentStore,
# )

# class DocumentService:
#     def __init__(self, directory: str):
#         self.directory = directory

#     def ingest_documents(self):
#          reader = SimpleDirectoryReader(self.directory)
#          return [Document(text=doc.text, metadata=doc.metadata) for doc in reader.load_data()]
#Settings.text_splitter = SentenceSplitter(chunk_size=1024)

from llama_index.core import Document, SimpleDirectoryReader
from llama_index.core import Settings
from llama_index.core.node_parser import SentenceSplitter
from typing import List

class DocumentService:
    def __init__(self, directory: str):
        self.directory = directory

    def ingest_documents(self):
        reader = SimpleDirectoryReader(self.directory)
        return [Document(text=doc.text, metadata=doc.metadata) for doc in reader.load_data()]
    

    def chunk_document(self, document: Document) -> List[Document]:
        parser = SentenceSplitter(chunk_size=512, chunk_overlap=20)
        print(document)
        nodes = parser.get_nodes_from_documents([document], show_progress=True)  # Pass as list
        print(f"Number of nodes created: {len(nodes)}") 
        return [Document(text=node.text, metadata=document.metadata) for node in nodes]

    # def chunk_document(self, document: Document) -> List[Document]:

    #     parser = SentenceSplitter(chunk_size=1024, chunk_overlap=20)
    #     nodes = parser.get_nodes_from_documents(documents)
    #     #chunks = self.splitter.split_text(document.text)

    #     #chunks = SentenceSplitter(chunk_size=1024, chunk_overlap=20)
        
    #     return [Document(text=chunk, metadata=document.metadata) for chunk in chunks]

    # def chunk_document(documents):
    #     print("hello got here now")
    #     node_parser = SentenceSplitter(chunk_size=1024, chunk_overlap=20)
    #     nodes = node_parser.get_nodes_from_documents(
    #     documents, show_progress=True
    #     ) 
    #     return nodes
         



# from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
# from llama_index.core import Settings

# documents = SimpleDirectoryReader("./data").load_data()

# Settings.chunk_size = 512
# Settings.chunk_overlap = 50

# index = VectorStoreIndex.from_documents(
#     documents,
# )

# query_engine = index.as_query_engine(similarity_top_k=4)


##


# from llama_index.core import Document, SimpleDirectoryReader
# from llama_index.core.node_parser import SentenceSplitter
# from llama_index.core import Settings
# from typing import List

# class DocumentService:
#    def __init__(self, directory: str):
#        self.directory = directory,
#        self.chunk_size = 512
       
#    def ingest_documents(self) -> List[Document]:
#        reader = SimpleDirectoryReader(
#            input_dir=self.directory,
#            text_splitter = SentenceSplitter(
#                chunk_size =self.chunk_size,
#                chunk_overlap=50
#            )
#        )
#        return [Document(text=doc.text, metadata=doc.metadata) 
#                for doc in reader.load_data()]