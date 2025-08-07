#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script test để kiểm tra các import có hoạt động không
"""

import sys
import os

# Thêm thư mục hiện tại vào Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

def test_imports():
    """
    Test các import cần thiết
    """
    print("🧪 BẮT ĐẦU TEST IMPORTS")
    print("=" * 40)
    
    try:
        print("1. Testing import pandas...")
        import pandas as pd
        print("✅ pandas imported successfully")
        
        print("2. Testing import numpy...")
        import numpy as np
        print("✅ numpy imported successfully")
        
        print("3. Testing import qdrant_client...")
        from qdrant_client import QdrantClient
        print("✅ qdrant_client imported successfully")
        
        print("4. Testing import src.utils.config...")
        from src.utils.config import QDRANT_API_KEY, QDRANT_URL
        print("✅ src.utils.config imported successfully")
        
        print("5. Testing import src.Logic.CosineSearch...")
        from src.Logic.CosineSearch import SKURecommendation
        print("✅ src.Logic.CosineSearch imported successfully")
        
        print("6. Testing import src.Logic.query...")
        from src.Logic.query import QueryVector
        print("✅ src.Logic.query imported successfully")
        
        print("7. Testing import src.utils.qdrantdb...")
        from src.utils.qdrantdb import QdrantDatabase
        print("✅ src.utils.qdrantdb imported successfully")
        
        print("8. Testing import src.Logic.Recommendation...")
        from src.Logic.Recommendation import (
            load_sales_data, 
            prepare_product_data, 
            search_similar_products, 
            display_results
        )
        print("✅ src.Logic.Recommendation imported successfully")
        
        print("\n🎉 TẤT CẢ IMPORTS THÀNH CÔNG!")
        print("✅ Hệ thống đã sẵn sàng để sử dụng")
        
        return True
        
    except ImportError as e:
        print(f"❌ Lỗi import: {str(e)}")
        print("💡 Kiểm tra:")
        print("   1. Đã cài đặt tất cả dependencies chưa?")
        print("   2. File config.py có tồn tại và đúng format không?")
        print("   3. Cấu trúc thư mục có đúng không?")
        return False
        
    except Exception as e:
        print(f"❌ Lỗi khác: {str(e)}")
        return False

def show_help():
    """
    Hiển thị hướng dẫn cài đặt
    """
    print("\n📋 HƯỚNG DẪN CÀI ĐẶT")
    print("=" * 40)
    print("1. Cài đặt dependencies:")
    print("   pip install pandas numpy qdrant-client sentence-transformers openpyxl")
    print()
    print("2. Kiểm tra file config.py có chứa:")
    print("   QDRANT_API_KEY = 'your_api_key'")
    print("   QDRANT_URL = 'your_qdrant_url'")
    print()
    print("3. Chạy test:")
    print("   python test_imports.py")
    print()
    print("4. Chạy recommendation:")
    print("   python run_recommendation.py")

if __name__ == "__main__":
    success = test_imports()
    
    if not success:
        show_help() 