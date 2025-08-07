from qdrant_client import QdrantClient, models
from src.utils.config import QDRANT_API_KEY, QDRANT_URL  

class CollectionManager:
    def __init__(self):
        self.client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)
        self.vector_size = 768 

    def create_collection(self, collection_name: str) -> bool:
        """
        Create a new collection in Qdrant
        
        Args:
            collection_name (str): Name of the collection to create
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Check if collection already exists
            collections = self.client.get_collections().collections
            if collection_name in [c.name for c in collections]:
                print(f"Collection '{collection_name}' already exists")
                return True

            # Create new collection
            self.client.create_collection(
                collection_name=collection_name,
                vectors_config=models.VectorParams(
                    size=self.vector_size,
                    distance=models.Distance.COSINE
                ),
            )
            print(f"Successfully created collection: {collection_name}")
            return True

        except Exception as e:
            print(f"Error creating collection {collection_name}: {str(e)}")
            return False

    def list_collections(self) -> list:
        """List all existing collections"""
        try:
            collections = self.client.get_collections().collections
            return [c.name for c in collections]
        except Exception as e:
            print(f"Error listing collections: {str(e)}")
            return []

    def delete_collection(self, collection_name: str) -> bool:
        """Delete a collection if it exists"""
        try:
            self.client.delete_collection(collection_name=collection_name)
            print(f"Successfully deleted collection: {collection_name}")
            return True
        except Exception as e:
            print(f"Error deleting collection {collection_name}: {str(e)}")
            return False
