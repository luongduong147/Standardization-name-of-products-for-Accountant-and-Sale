# Hệ Thống Tìm Kiếm Sản Phẩm Tương Tự

## Mô tả
Hệ thống này sử dụng CosineSearch và dữ liệu Sales_data để tìm top 5 sản phẩm tương tự cho một sản phẩm ví dụ.

## Cấu trúc Files

### Files chính:
- `src/Logic/Recommendation.py`: Script chính để tìm kiếm sản phẩm tương tự
- `src/test_recommendation.py`: Script demo và test chức năng
- `src/Logic/CosineSearch.py`: Module tìm kiếm cosine similarity
- `src/Logic/query.py`: Module xử lý query vector
- `src/utils/qdrantdb.py`: Module kết nối Qdrant database

### Dữ liệu:
- `Input/`: Thư mục chứa các file Excel với dữ liệu Sales
  - `File gốc SKU.xlsx`
  - `File mã SKU.xlsx`
  - `File mã SKU gốc.xlsx`

## Cách sử dụng

### 1. Chạy Demo tự động
```bash
cd src
python test_recommendation.py
```
Sau đó chọn option 1 để chạy demo tự động.

### 2. Chế độ tương tác
```bash
cd src
python test_recommendation.py
```
Sau đó chọn option 2 để vào chế độ tương tác, cho phép bạn chọn sản phẩm cụ thể.

### 3. Sử dụng trực tiếp trong code
```python
from src.Logic.Recommendation import (
    load_sales_data, 
    prepare_product_data, 
    search_similar_products, 
    display_results
)

# Tải dữ liệu
df = load_sales_data()

# Chuẩn bị dữ liệu sản phẩm
products = prepare_product_data(df)

# Tìm kiếm sản phẩm tương tự
results = search_similar_products(
    products=products,
    example_product="Tên sản phẩm ví dụ",
    top_k=5
)

# Hiển thị kết quả
display_results(results)
```

## Chức năng chính

### 1. `load_sales_data(file_path=None)`
- Tự động tìm và tải file Excel chứa dữ liệu Sales từ thư mục Input
- Hỗ trợ các file: `File gốc SKU.xlsx`, `File mã SKU.xlsx`, `File mã SKU gốc.xlsx`

### 2. `prepare_product_data(df, text_column=None)`
- Chuẩn bị dữ liệu sản phẩm từ DataFrame
- Tự động tìm cột chứa tên sản phẩm
- Loại bỏ các giá trị trùng lặp và null

### 3. `search_similar_products(products, example_product=None, top_k=5)`
- Tìm top k sản phẩm tương tự cho một sản phẩm ví dụ
- Sử dụng CosineSearch với embedding model `all-MiniLM-L6-v2`
- Kết nối với Qdrant database để tìm kiếm

### 4. `display_results(results)`
- Hiển thị kết quả tìm kiếm một cách đẹp mắt
- Hiển thị score similarity và thông tin payload

## Yêu cầu hệ thống

### Dependencies:
```bash
pip install pandas numpy qdrant-client sentence-transformers openpyxl
```

### Cấu hình:
- Cần có file `src/utils/config.py` với các thông tin:
  - `QDRANT_API_KEY`: API key của Qdrant Cloud
  - `QDRANT_URL`: URL của Qdrant Cloud

## Luồng hoạt động

1. **Tải dữ liệu**: Đọc file Excel từ thư mục Input
2. **Chuẩn bị dữ liệu**: Trích xuất danh sách sản phẩm duy nhất
3. **Embedding**: Chuyển đổi tên sản phẩm thành vector sử dụng model `all-MiniLM-L6-v2`
4. **Tìm kiếm**: Sử dụng cosine similarity để tìm sản phẩm tương tự
5. **Hiển thị kết quả**: Trả về top 5 sản phẩm có độ tương đồng cao nhất

## Ví dụ kết quả

```
============================================================
KẾT QUẢ TÌM KIẾM SẢN PHẨM TƯƠNG TỰ
============================================================
Sản phẩm gốc: Samsung Galaxy S21
Số lượng sản phẩm tương tự tìm thấy: 5

Top 5 sản phẩm tương tự:
------------------------------------------------------------
1. Score: 0.9234
   product_name: Samsung Galaxy S21 Ultra
   category: Smartphone

2. Score: 0.8956
   product_name: Samsung Galaxy S20
   category: Smartphone

3. Score: 0.8765
   product_name: iPhone 13
   category: Smartphone
```

## Lưu ý

1. **Dữ liệu**: Đảm bảo có file Excel chứa dữ liệu Sales trong thư mục Input
2. **Kết nối**: Cần có kết nối internet để truy cập Qdrant Cloud
3. **API Key**: Cần cấu hình đúng QDRANT_API_KEY và QDRANT_URL
4. **Model**: Sử dụng model `all-MiniLM-L6-v2` cho embedding, có thể thay đổi trong `src/Logic/query.py`

## Troubleshooting

### Lỗi thường gặp:

1. **"Không tìm thấy file Sales data"**
   - Kiểm tra thư mục Input có file Excel chứa "SKU" trong tên
   - Đảm bảo file không bị mở bởi Excel

2. **"Lỗi kết nối Qdrant"**
   - Kiểm tra QDRANT_API_KEY và QDRANT_URL trong config
   - Kiểm tra kết nối internet

3. **"Không có kết quả tìm kiếm"**
   - Kiểm tra collection trong Qdrant có dữ liệu
   - Kiểm tra vector size có khớp với model embedding

## Liên hệ
Nếu có vấn đề hoặc cần hỗ trợ, vui lòng liên hệ team phát triển. 