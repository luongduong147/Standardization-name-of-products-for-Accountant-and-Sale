import os
import sys
import pandas as pd 
import numpy as np
from qdrant_client import QdrantClient, models

current_dir = os.path.dirname(os.path.abspath(__file__))  
src_dir = os.path.dirname(current_dir)   
if src_dir not in sys.path:
    sys.path.append(src_dir)
print(f"Python path: {sys.path}")

from utils.Embedding_model import Embedding
from Logic.Collection import CollectionManager
from utils.config import QDRANT_API_KEY, QDRANT_URL

def upload_skus_to_qdrant():
    try:
        # Create Collection
        collection = CollectionManager()
        success = collection.create_collection('SKU sản phẩm sách')
        if not success:
            print("Failed to create collection")
            return
            
        print("Available collections:", collection.list_collections())

        # Read the data sheet (Excel)
        df = pd.read_excel(r'C:\Users\DuongTungLuong(RAFFL\Working Code\SKU Recommendation\Product_standardizer\Input\File mã SKU gốc.xlsx')
        if 'Tên' not in df.columns:
            print("Column 'Tên' not found in Excel file")
            print("Available columns:", df.columns.tolist())
            return

        # Clean and prepare SKU list
        df['Tên'] = df['Tên'].astype(str)
        sku_list = df['Tên'].tolist()
        
        # Create embeddings
        eb = Embedding('dangvantuan/vietnamese-embedding')
        product_embeddings = eb.embedding_name(sku_list)

        # Prepare payload data
        points = []
        for i, (embedding, row) in enumerate(zip(product_embeddings, df.itertuples())):
            try:
                point = {
                    "id": i,
                    "vector": embedding.tolist(),
                    "payload": {
                        "SKU": getattr(row, 'SKU', f'SKU_{i}'),  # Use SKU from Excel or generate one
                        "Ten_SKU": row.Tên,
                        "metadata": {
                            "index": i
                        }
                    }
                }
                points.append(point)
            except Exception as e:
                print(f"Error preparing point {i}: {str(e)}")

        # Upload to Qdrant with batching and retry logic
        client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY, timeout=300)  # 5 minutes timeout
        
        # Split points into batches of 100
        batch_size = 100
        total_uploaded = 0
        
        for i in range(0, len(points), batch_size):
            batch = points[i:i + batch_size]
            max_retries = 3
            retry_count = 0
            
            while retry_count < max_retries:
                try:
                    client.upsert(
                        collection_name='SKU sản phẩm sách',
                        points=batch,
                        wait=True  # Wait for operation to complete
                    )
                    total_uploaded += len(batch)
                    print(f"Successfully uploaded batch {i//batch_size + 1}/{(len(points)-1)//batch_size + 1} ({total_uploaded}/{len(points)} points)")
                    break
                except Exception as e:
                    retry_count += 1
                    if retry_count == max_retries:
                        print(f"Failed to upload batch after {max_retries} retries. Error: {str(e)}")
                        raise
                    print(f"Retry {retry_count}/{max_retries} after error: {str(e)}")
                    import time
                    time.sleep(2 ** retry_count)  # Exponential backoff
        
        print(f"\nUpload complete! Total points uploaded: {total_uploaded}")
        
        # Verify upload
        collection_info = client.get_collection('SKU sản phẩm sách')
        print(f"\nCollection info:")
        print(f"Points count: {collection_info.points_count}")
        print(f"Vectors size: {collection_info.config.params.vectors.size}")  # Updated path to vector size
        print(f"Collection status: {collection_info.status}")
        
    except Exception as e:
        print(f"Error during upload process: {str(e)}")

if __name__ == "__main__":
    upload_skus_to_qdrant()
