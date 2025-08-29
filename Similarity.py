import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

vec1 = np.array([[1, 2, 3]])
vec2 = np.array([[2, 3, 4]])

cos_sim = cosine_similarity(vec1, vec2)

print(f"Cosine Similarity: {cos_sim[0][0]}")
