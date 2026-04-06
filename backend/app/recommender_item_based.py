import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import warnings
warnings.filterwarnings('ignore')

print("="*60)
print("AMAZON PRODUCT RECOMMENDER SYSTEM")
print("ITEM-ITEM COLLABORATIVE FILTERING")
print("="*60)

# Load dataset
print("\n📂 Loading dataset...")
df = pd.read_csv('ratings_Electronics.csv', 
                 names=['userId', 'productId', 'Rating', 'timestamp'])
df = df.drop('timestamp', axis=1)
print(f"✅ Loaded {df.shape[0]:,} rows")

# Take sample
df = df.iloc[:200000]
print(f"✅ Using {df.shape[0]:,} rows")

# Filter users with at least 10 ratings
user_counts = df['userId'].value_counts()
active_users = user_counts[user_counts >= 10].index
df_filtered = df[df['userId'].isin(active_users)]
print(f"✅ Users with >=10 ratings: {df_filtered['userId'].nunique():,}")
print(f"✅ Unique products: {df_filtered['productId'].nunique():,}")

# ============================================
# CREATE USER-ITEM MATRIX
# ============================================
print("\n📊 Creating user-item matrix...")
user_item_matrix = df_filtered.pivot(index='userId', columns='productId', values='Rating').fillna(0)
print(f"Matrix: {user_item_matrix.shape[0]} users × {user_item_matrix.shape[1]} products")

# ============================================
# ITEM-ITEM SIMILARITY (Transpose)
# ============================================
print("\n" + "="*60)
print("🔄 CALCULATING ITEM-ITEM SIMILARITY")
print("="*60)

# Transpose - now rows are products, columns are users
item_user_matrix = user_item_matrix.T
print(f"Item-User matrix: {item_user_matrix.shape[0]} products × {item_user_matrix.shape[1]} users")

# Calculate item similarity
print("Computing item similarity matrix...")
item_similarity = cosine_similarity(item_user_matrix)
print(f"✅ Item similarity matrix created: {item_similarity.shape}")

# Create dataframe for easier lookup
item_sim_df = pd.DataFrame(item_similarity, 
                           index=item_user_matrix.index, 
                           columns=item_user_matrix.index)
print(f"✅ Item similarity DataFrame: {item_sim_df.shape}")

# ============================================
# POPULARITY BASELINE
# ============================================
# print("\n" + "="*60)
# print("🔥 POPULARITY BASED (Baseline)")
# print("="*60)

# popular = df_filtered.groupby('productId')['Rating'].count().sort_values(ascending=False).head(5)
# print("Top 5 products by popularity:")
# for i, (prod, count) in enumerate(popular.items(), 1):
#     avg = df_filtered[df_filtered['productId']==prod]['Rating'].mean()
#     print(f"{i}. {prod[:35]}... | {count} ratings | Avg: {avg:.2f}/5")

# # ============================================
# # ITEM-BASED RECOMMENDATION FUNCTION
# # ============================================
# print("\n" + "="*60)
# print("🎯 ITEM-BASED COLLABORATIVE FILTERING")
# print("="*60)

def get_item_based_recommendations(user_id, df_ratings, item_sim_df, user_item_matrix, n=5):
    print("recommender started")
    """
    Recommend items similar to what user already liked
    """
    # Get user's rated products
    user_data = df_ratings[df_ratings['userId'] == user_id]
    
    if len(user_data) == 0:
        return None, "User not found"
    
    # Get user's top rated products (rating >= 4)
    liked_products = user_data[user_data['Rating'] >= 4]['productId'].tolist()
    
    if len(liked_products) == 0:
        # If no highly rated products, take any rated products
        liked_products = user_data['productId'].tolist()
    
    print(f"   User has {len(liked_products)} liked products")
    
    # For each liked product, find similar products
    similar_products = {}
    
    for product in liked_products[:5]:  # Limit to top 5 liked products
        if product in item_sim_df.index:
            # Get top 10 similar products to this product
            sim_series = item_sim_df[product].sort_values(ascending=False)
            
            for sim_product, sim_score in sim_series.items():
                if sim_product != product and sim_score > 0:
                    if sim_product not in similar_products:
                        similar_products[sim_product] = []
                    similar_products[sim_product].append(sim_score)
    
    # Calculate average similarity score
    recommendations = []
    for product, scores in similar_products.items():
        # Check if user already rated this product
        if product not in user_data['productId'].tolist():
            avg_score = np.mean(scores)
            recommendations.append((product, avg_score))
    
    # Sort by similarity score
    recommendations.sort(key=lambda x: x[1], reverse=True)
    
    return recommendations[:n], None

# # ============================================
# # SHOW RECOMMENDATIONS FOR SAMPLE USERS
# # ============================================
# print("\n" + "="*60)
# print("🎁 PERSONALIZED RECOMMENDATIONS (Item-Based)")
# print("="*60)

# # Get sample users
# sample_users = df_filtered['userId'].unique()[:3]

# for i, user in enumerate(sample_users, 1):
#     print(f"\n{'─'*50}")
#     print(f"👤 USER {i}: {user}")
#     print(f"{'─'*50}")
    
#     # User stats
#     user_data = df_filtered[df_filtered['userId'] == user]
#     print(f"📊 Rated products: {len(user_data)}")
#     print(f"⭐ Average rating: {user_data['Rating'].mean():.2f}/5")
    
#     # Show user's top rated products
#     print(f"\n📌 User's top rated products:")
#     top_products = user_data.sort_values('Rating', ascending=False).head(3)
#     for _, row in top_products.iterrows():
#         stars = "⭐" * int(row['Rating'])
#         print(f"   • {row['productId'][:40]}... → {stars} ({row['Rating']}/5)")
    
# Get item-based recommendations
def get_recs(user, n=5):
        recs, error = get_item_based_recommendations(user, df_filtered, item_sim_df, user_item_matrix, n=5)
        if error:
            print(f"\n⚠️ {error}")
        else:
            return recs
            # print(f"\n🔔 TOP 5 RECOMMENDATIONS (Similar to what you liked):")
            # for j, (prod, score) in enumerate(recs, 1):
            #     # Convert similarity score to 1-5 scale for display
            #     display_score = 2 + (score * 3)  # Map 0-1 to 2-5
            #     display_score = min(5.0, max(1.0, display_score))
            #     stars = "⭐" * int(round(display_score))
                
            #     # Get product info
            #     product_avg = df_filtered[df_filtered['productId'] == prod]['Rating'].mean()
            #     print(f"   {j}. {prod[:40]}...")
            #     print(f"      Similarity: {score:.2f} | Avg rating: {product_avg:.2f}/5 → {stars}")

# # ============================================
# # COMPARE USER-BASED VS ITEM-BASED
# # ============================================
# print("\n" + "="*60)
# print("📊 COMPARISON: User-Based vs Item-Based")
# print("="*60)

# print("\n🔍 For a sample product, find similar products:")
# sample_product = popular.index[0]
# print(f"\nSample Product: {sample_product}")

# if sample_product in item_sim_df.index:
#     similar_to_sample = item_sim_df[sample_product].sort_values(ascending=False).head(6)
#     print(f"\nProducts similar to {sample_product[:30]}...:")
#     for prod, score in list(similar_to_sample.items())[1:6]:  # Skip itself
#         print(f"   • {prod[:35]}... → Similarity: {score:.3f}")

# # ============================================
# # SIMPLE EVALUATION
# # ============================================
# print("\n" + "="*60)
# print("📊 MODEL EVALUATION")
# print("="*60)

# np.random.seed(42)
# test_users = np.random.choice(df_filtered['userId'].unique(), 
#                               size=min(30, df_filtered['userId'].nunique()), 
#                               replace=False)

# errors = []
# for user in test_users:
#     user_data = df_filtered[df_filtered['userId'] == user]
#     if len(user_data) < 3:
#         continue
    
#     train_data = user_data.sample(frac=0.8, random_state=42)
#     test_data = user_data.drop(train_data.index)
    
#     if len(test_data) == 0:
#         continue
    
#     user_avg = train_data['Rating'].mean()
    
#     for _, row in test_data.iterrows():
#         actual = row['Rating']
#         predicted = user_avg
#         errors.append((actual - predicted) ** 2)

# if errors:
#     rmse = np.sqrt(np.mean(errors))
#     print(f"✅ RMSE Score: {rmse:.4f}")

# print("\n" + "="*60)
# print("✅ ITEM-BASED RECOMMENDER READY!")
# print("="*60)
# print("\n📌 HOW ITEM-BASED WORKS:")
# print("1. Finds products user liked (rated 4 or 5)")
# print("2. Finds products SIMILAR to those liked products")
# print("3. Recommends those similar products")
# print("\n📌 When to use Item-Based:")
# print("• When product catalog is smaller than user base")
# print("• When you want 'similar products' recommendations")
# print("• For 'customers who bought this also bought' feature")