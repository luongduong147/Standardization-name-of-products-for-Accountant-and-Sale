from src.utils.Embedding_model import Embedding

class QueryVector:
    def __init__(self, product_list: list):
        self.product_list = product_list
        self.model = Embedding('dangvantuan/vietnamese-embedding')

    def query_vector(self) -> list:
        try:
            query_vectors = self.model.embedding_name(self.product_list)
            return query_vectors.tolist()
        except Exception as e:
            print(f"Lỗi trong quá trình embedding: {str(e)}")
            return []

    def get_product_embeddings(self, collection_name: str = None):
        vectors=self.query_vector()
        if collection_name:
            try:
                self.model.save_embedding(vectors, collection_name)
                print(f"Vector Embedd được save tới collection: {collection_name}")
            except Exception as e:
                print(f"Lỗi saving to database: {str(e)}")