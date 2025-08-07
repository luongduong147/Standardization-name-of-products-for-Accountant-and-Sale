import numpy as np
from sentence_transformers import SentenceTransformer, util
from transformers import AutoTokenizer, AutoModel, AutoModelForSequenceClassification
from pyvi.ViTokenizer import tokenize
import qdrant_client
from .qdrantdb import QdrantDatabase  # Using relative import
from .config import get_config, QDRANT_API_KEY, QDRANT_URL  # Use relative import

config_app = get_config()
class Embedding:
    """Model_path: Tên model embedding"""
    def __init__(self, model_path):
        self.model = SentenceTransformer(model_path)

    def embedding_name(self, product_list):
        """product_list: Danh sách SKU"""
        self.tokenizer_sent = [tokenize(sent) for sent in product_list]
        product_embeddings = self.model.encode(self.tokenizer_sent)
        return product_embeddings
    
    def save_embedding(self,product_embeddings, name: str):
        save_embedded=QdrantDatabase(QDRANT_URL, QDRANT_API_KEY,collection_name=name)
        List_saved=save_embedded.upload(product_embeddings)
            
