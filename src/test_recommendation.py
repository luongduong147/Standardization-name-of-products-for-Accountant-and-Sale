#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script demo để test chức năng tìm kiếm sản phẩm tương tự
Sử dụng CosineSearch và dữ liệu Sales_data
"""

import sys
import os

# Thêm thư mục gốc vào path để có thể import các module
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
sys.path.append(project_root)

from src.Logic.Recommendation import (
    load_sales_data, 
    prepare_product_data, 
    search_similar_products, 
    display_results
)

def demo_search():
    """
    Demo chức năng tìm kiếm sản phẩm tương tự
    """
    print("🚀 BẮT ĐẦU DEMO TÌM KIẾM SẢN PHẨM TƯƠNG TỰ")
    print("=" * 60)
    
    try:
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
        
        print("\n✅ Demo hoàn thành!")
        
    except Exception as e:
        print(f"❌ Lỗi trong quá trình demo: {str(e)}")

def interactive_search():
    """
    Chế độ tương tác để người dùng chọn sản phẩm
    """
    print("🎮 CHẾ ĐỘ TƯƠNG TÁC")
    print("=" * 60)
    
    try:
        # Tải dữ liệu
        df = load_sales_data()
        if df is None:
            return
        
        products = prepare_product_data(df)
        if not products:
            return
        
        # Hiển thị danh sách sản phẩm
        print("\n📋 Danh sách sản phẩm có sẵn:")
        for i, product in enumerate(products[:20], 1):  # Hiển thị 20 sản phẩm đầu
            print(f"{i:2d}. {product}")
        
        if len(products) > 20:
            print(f"... và {len(products) - 20} sản phẩm khác")
        
        # Cho phép người dùng chọn
        while True:
            try:
                choice = input(f"\n🎯 Chọn số thứ tự sản phẩm (1-{min(20, len(products))}) hoặc 'q' để thoát: ")
                
                if choice.lower() == 'q':
                    print("👋 Tạm biệt!")
                    break
                
                choice_idx = int(choice) - 1
                if 0 <= choice_idx < len(products):
                    selected_product = products[choice_idx]
                    print(f"\n🔍 Đang tìm kiếm sản phẩm tương tự cho: {selected_product}")
                    
                    results = search_similar_products(
                        products=products,
                        example_product=selected_product,
                        top_k=5
                    )
                    
                    display_results(results)
                    
                    # Hỏi có muốn tiếp tục không
                    continue_choice = input("\n🔄 Bạn có muốn tìm kiếm sản phẩm khác? (y/n): ")
                    if continue_choice.lower() != 'y':
                        print("👋 Tạm biệt!")
                        break
                else:
                    print("❌ Số thứ tự không hợp lệ!")
                    
            except ValueError:
                print("❌ Vui lòng nhập số hợp lệ!")
            except KeyboardInterrupt:
                print("\n👋 Tạm biệt!")
                break
                
    except Exception as e:
        print(f"❌ Lỗi: {str(e)}")

def main():
    """
    Menu chính
    """
    print("🎯 HỆ THỐNG TÌM KIẾM SẢN PHẨM TƯƠNG TỰ")
    print("=" * 60)
    print("1. Demo tự động")
    print("2. Chế độ tương tác")
    print("3. Thoát")
    
    while True:
        try:
            choice = input("\n🎮 Chọn chế độ (1-3): ")
            
            if choice == "1":
                demo_search()
                break
            elif choice == "2":
                interactive_search()
                break
            elif choice == "3":
                print("👋 Tạm biệt!")
                break
            else:
                print("❌ Lựa chọn không hợp lệ!")
                
        except KeyboardInterrupt:
            print("\n👋 Tạm biệt!")
            break
        except Exception as e:
            print(f"❌ Lỗi: {str(e)}")

if __name__ == "__main__":
    main() 