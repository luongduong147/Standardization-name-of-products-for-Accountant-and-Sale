import sys
import os

# Thêm thư mục gốc vào path để có thể import các module
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(os.path.dirname(current_dir))
sys.path.append(project_root)

from src.utils.qdrantdb import QdrantDatabase
from src.Logic.query import QueryVector
from qdrant_client import models
from src.utils.config import QDRANT_API_KEY, QDRANT_URL

class SKURecommendation:
    """Gợi ý sản phẩm có liên quan từ VectorDB"""
    def __init__(self, product_list: list, collection_name: str = "SKU_collection"):
        """
        Khởi tạo với danh sách sản phẩm cần tìm và tên collection
        
        Args:
            product_list (list): Danh sách sản phẩm cần tìm kiếm tương đồng
            collection_name (str): Tên collection trong Qdrant chứa các vector đã được embed
        """
        self.product_list = product_list
        self.vectors = QueryVector(self.product_list)
        self.database = QdrantDatabase(QDRANT_URL, QDRANT_API_KEY, collection_name=collection_name)
    
    def search_relate_SKU(self, limit: int = 5) -> list:
        """
        Tìm kiếm top 5 sản phẩm tương đồng cho mỗi sản phẩm trong danh sách
        
        Args:
            limit (int): Số lượng sản phẩm tương đồng muốn tìm cho mỗi sản phẩm
            
        Returns:
            list: Danh sách các sản phẩm tương đồng cho mỗi sản phẩm đầu vào
        """
        try:
            # Lấy vector của các sản phẩm đầu vào
            query_vectors = self.vectors.query_vector()
            
            # Danh sách kết quả cho tất cả các sản phẩm
            all_results = []
            
            # Tìm kiếm cho từng sản phẩm
            for i, query_vector in enumerate(query_vectors):
                # Tìm kiếm top k sản phẩm tương đồng
                search_results = self.database.search(
                    query_vector=query_vector,
                    limit=limit
                )
                
                # Lưu kết quả tìm kiếm cho sản phẩm hiện tại
                product_results = {
                    "input_product": self.product_list[i],
                    "similar_products": search_results
                }
                all_results.append(product_results)
            
            return all_results
            
        except Exception as e:
            print(f"Lỗi trong quá trình tìm kiếm: {str(e)}")
            return []