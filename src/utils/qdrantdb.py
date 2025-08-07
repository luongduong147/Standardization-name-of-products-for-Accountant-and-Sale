import numpy as np
import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(os.path.dirname(current_dir))
sys.path.append(project_root)

from qdrant_client import QdrantClient
from qdrant_client.http.models import VectorParams, PointStruct
from src.utils.config import QDRANT_API_KEY, QDRANT_URL

class QdrantDatabase:
    def __init__(self, url, api_key, collection_name="my_collection"):
        """Khởi tạo kết nối đến Qdrant Cloud."""
        self.client = QdrantClient(
            url=url,
            api_key=api_key,
        )
        self.collection_name = collection_name
        self.vector_size = 768  # Kích thước vector (thay đổi theo mô hình embedding của bạn)
        self._create_collection_if_not_exists()

    def _create_collection_if_not_exists(self):
        """Tạo collection nếu chưa tồn tại."""
        collections = self.client.get_collections().collections
        if self.collection_name not in [c.name for c in collections]:
            self.client.recreate_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(size=self.vector_size, distance="Cosine")
            )

    def upload(self, points):
        """Tải lên nhiều vector cùng với payload."""
        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )

    def search(self, query_vector, limit=5):
        """Tìm kiếm vector gần nhất."""
        search_result = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_vector,
            limit=limit
        )
        return search_result

    def add(self, point_id, vector, payload=None):
        """Thêm một vector mới với ID và payload."""
        point = PointStruct(id=point_id, vector=vector, payload=payload)
        self.client.upsert(
            collection_name=self.collection_name,
            points=[point]
        )

    def delete(self, point_id):
        """Xóa vector theo ID."""
        self.client.delete(
            collection_name=self.collection_name,
            points_selector=[point_id]
        )


