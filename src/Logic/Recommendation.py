import pandas as pd
import numpy as np
import sys
import os

# Thêm thư mục gốc vào path để có thể import các module
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(os.path.dirname(current_dir))
sys.path.append(project_root)

from src.Logic.CosineSearch import SKURecommendation
from src.utils.config import QDRANT_API_KEY, QDRANT_URL

def load_sales_data(file_path: str = None):
    """
    Tải dữ liệu Sales từ file Excel
    """
    if file_path is None:
        # Tìm file Sales data trong thư mục Input
        input_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "Input")
        sales_files = [f for f in os.listdir(input_dir) if "SKU" in f and f.endswith('.xlsx') and not f.startswith('~')]
        
        if not sales_files:
            raise FileNotFoundError("Không tìm thấy file Sales data trong thư mục Input")
        
        file_path = os.path.join(input_dir, sales_files[0])
        print(f"Sử dụng file: {sales_files[0]}")
    
    try:
        # Đọc file Excel
        df = pd.read_excel(file_path)
        print(f"Đã tải dữ liệu với {len(df)} sản phẩm")
        print(f"Các cột có sẵn: {list(df.columns)}")
        return df
    except Exception as e:
        print(f"Lỗi khi tải file: {str(e)}")
        return None

def prepare_product_data(df, text_column: str = None):
    """
    Chuẩn bị dữ liệu sản phẩm cho việc tìm kiếm
    """
    if df is None or len(df) == 0:
        return []
    
    # Tìm cột chứa thông tin sản phẩm
    if text_column is None:
        # Tự động tìm cột phù hợp
        possible_columns = ['Tên sản phẩm', 'Product Name', 'SKU', 'Mã SKU', 'Tên', 'Name']
        text_column = None
        for col in possible_columns:
            if col in df.columns:
                text_column = col
                break
        
        if text_column is None:
            # Sử dụng cột đầu tiên nếu không tìm thấy
            text_column = df.columns[0]
    
    print(f"Sử dụng cột: {text_column}")
    
    # Lấy danh sách sản phẩm
    products = df[text_column].dropna().unique().tolist()
    print(f"Tìm thấy {len(products)} sản phẩm duy nhất")
    
    return products

def search_similar_products(products: list, example_product: str = None, top_k: int = 5):
    """
    Tìm top k sản phẩm tương tự cho một sản phẩm ví dụ
    """
    if not products:
        print("Không có dữ liệu sản phẩm để tìm kiếm")
        return None
    
    # Nếu không có sản phẩm ví dụ, chọn sản phẩm đầu tiên
    if example_product is None:
        example_product = products[0]
        print(f"Sử dụng sản phẩm ví dụ: {example_product}")
    
    # Kiểm tra xem sản phẩm ví dụ có trong danh sách không
    if example_product not in products:
        print(f"Sản phẩm '{example_product}' không có trong dữ liệu")
        print("Các sản phẩm có sẵn:")
        for i, product in enumerate(products[:10]):  # Hiển thị 10 sản phẩm đầu
            print(f"{i+1}. {product}")
        return None
    
    try:
        # Khởi tạo SKURecommendation
        recommender = SKURecommendation([example_product])
        
        # Tìm kiếm sản phẩm tương tự
        results = recommender.search_relate_SKU(limit=top_k)
        
        if results and len(results) > 0:
            return results[0]  # Lấy kết quả cho sản phẩm đầu tiên
        else:
            print("Không tìm thấy kết quả tìm kiếm")
            return None
            
    except Exception as e:
        print(f"Lỗi trong quá trình tìm kiếm: {str(e)}")
        return None

def display_results(results: dict):
    """
    Hiển thị kết quả tìm kiếm
    """
    if not results:
        print("Không có kết quả để hiển thị")
        return
    
    print("\n" + "="*60)
    print("KẾT QUẢ TÌM KIẾM SẢN PHẨM TƯƠNG TỰ")
    print("="*60)
    
    input_product = results.get("input_product", "Không xác định")
    similar_products = results.get("similar_products", [])
    
    print(f"Sản phẩm gốc: {input_product}")
    print(f"Số lượng sản phẩm tương tự tìm thấy: {len(similar_products)}")
    print("\nTop 5 sản phẩm tương tự:")
    print("-" * 60)
    
    for i, product in enumerate(similar_products, 1):
        score = product.score if hasattr(product, 'score') else "N/A"
        payload = product.payload if hasattr(product, 'payload') else {}
        
        print(f"{i}. Score: {score:.4f}")
        if payload:
            for key, value in payload.items():
                print(f"   {key}: {value}")
        print()

def main():
    """
    Hàm chính để chạy script tìm kiếm sản phẩm tương tự
    """
    print("Bắt đầu tải dữ liệu Sales...")
    
    # Tải dữ liệu Sales
    df = load_sales_data()
    if df is None:
        return
    
    # Chuẩn bị dữ liệu sản phẩm
    products = prepare_product_data(df)
    if not products:
        return
    
    # Tìm kiếm sản phẩm tương tự
    print("\nBắt đầu tìm kiếm sản phẩm tương tự...")
    results = search_similar_products(products, top_k=5)
    
    # Hiển thị kết quả
    display_results(results)

if __name__ == "__main__":
    main()
