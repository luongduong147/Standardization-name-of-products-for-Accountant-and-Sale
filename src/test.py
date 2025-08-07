# # Example usage
# from src.Logic.CosineSearch import SKURecommendation
# product_list = ["Product A", "Product B"]
# recommender = SKURecommendation(
#     product_list=product_list,
#     collection_name="SKU_collection"  # Use the collection name where your SKUs are stored
# )

# # Get similar SKUs
# similar_products = recommender.search_relate_SKU(limit=5)

# # Process results
# for result in similar_products:
#     print(f"\nFor product: {result['input_product']}")
#     print("Similar products:")
#     for similar in result['similar_products']:
#         print(f"- Score: {similar.score}, ID: {similar.id}")

from src.utils.Embedding_model import Embedding
from src.Logic.query import QueryVector
import pandas as pd

# Read the Excel file
df = pd.read_excel(r'C:\Users\DuongTungLuong(RAFFL\Working Code\SKU Recommendation\Product_standardizer\Input\File mã SKU gốc.xlsx')
df = df.reset_index(drop=True)

# Group products by 'Tên nhóm SKU'
grouped_df = df.groupby('Tên nhóm SKU')

# Process each group
for group_name, group_data in grouped_df:
    try:
        # Get list of products in this group
        product_list = group_data['Tên'].tolist()
        
        # Create QueryVector instance
        query_vector = QueryVector(product_list)
        
        # Get embeddings and save to database
        # Using group name as collection name
        collection_name = str(group_name).strip()  # Ensure the group name is string and clean
        query_vector.get_product_embeddings(collection_name=collection_name)
        
        print(f"Successfully processed group: {group_name}")
        print(f"Number of products in group: {len(product_list)}")
        print("-" * 50)
        
    except Exception as e:
        print(f"Error processing group {group_name}: {str(e)}")
        continue

print("Processing completed!")


