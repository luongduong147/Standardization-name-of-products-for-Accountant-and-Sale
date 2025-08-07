#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script đơn giản để chạy hệ thống tìm kiếm sản phẩm tương tự
Chạy từ thư mục gốc của project
"""

import sys
import os

# Thêm thư mục hiện tại vào Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

def main():
    """
    Hàm chính để chạy recommendation
    """
    try:
        # Import các module cần thiết
        from src.Logic.Recommendation import (
            load_sales_data, 
            prepare_product_data, 
            search_similar_products, 
            display_results
        )
        
        print("🚀 BẮT ĐẦU HỆ THỐNG TÌM KIẾM SẢN PHẨM TƯƠNG TỰ")
        print("=" * 60)
        
        # Bước 1: Tải dữ liệu Sales
        print("📊 Bước 1: Tải dữ liệu Sales...")
        df = load_sales_data()
        if df is None:
            print("❌ Không thể tải dữ liệu Sales")
            return
        
        # Bước 2: Chuẩn bị dữ liệu sản phẩm
        print("\n🔧 Bước 2: Chuẩn bị dữ liệu sản phẩm...")
        products = prepare_product_data(df)
        if not products:
            print("❌ Không có dữ liệu sản phẩm")
            return
        
        # Hiển thị một số sản phẩm mẫu
        print("\n📋 Một số sản phẩm có sẵn:")
        for i, product in enumerate(products[:5], 1):
            print(f"   {i}. {product}")
        
        # Bước 3: Tìm kiếm sản phẩm tương tự
        print("\n🔍 Bước 3: Tìm kiếm sản phẩm tương tự...")
        
        # Sử dụng sản phẩm đầu tiên làm ví dụ
        example_product = products[0]
        print(f"🎯 Sản phẩm ví dụ: {example_product}")
        
        results = search_similar_products(
            products=products,
            example_product=example_product,
            top_k=5
        )
        
        # Bước 4: Hiển thị kết quả
        print("\n📈 Bước 4: Hiển thị kết quả...")
        display_results(results)
        
        print("\n✅ Hoàn thành!")
        
    except ImportError as e:
        print(f"❌ Lỗi import: {str(e)}")
        print("💡 Hãy đảm bảo bạn đang chạy script từ thư mục gốc của project")
        print("💡 Cấu trúc thư mục nên như sau:")
        print("   Product_standardizer/")
        print("   ├── run_recommendation.py")
        print("   ├── src/")
        print("   │   ├── Logic/")
        print("   │   │   ├── Recommendation.py")
        print("   │   │   └── CosineSearch.py")
        print("   │   └── utils/")
        print("   │       └── config.py")
        print("   └── Input/")
        print("       └── File mã SKU.xlsx")
        
    except Exception as e:
        print(f"❌ Lỗi: {str(e)}")
        print("💡 Kiểm tra:")
        print("   1. File config.py có đúng QDRANT_API_KEY và QDRANT_URL")
        print("   2. Có file Excel trong thư mục Input")
        print("   3. Kết nối internet để truy cập Qdrant Cloud")

if __name__ == "__main__":
    main() 