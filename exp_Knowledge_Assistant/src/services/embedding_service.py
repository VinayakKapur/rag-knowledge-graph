#from llama_index.core.embeddings.openai import OpenAIEmbedding
from llama_index.embeddings.openai import OpenAIEmbedding

class EmbeddingService:
    def __init__(
        self,
        api_key: str,
        model_name: str = "text-embedding-ada-002",
        batch_size: int = 10,
        max_retries: int = 3
    ):
        self.model = OpenAIEmbedding(
            api_key=api_key,
            model_name=model_name,
            batch_size=batch_size,
            max_retries=max_retries
        )

    
    def generate_embedding(self, text: str):
        return self.model.get_text_embedding(text) 
    

