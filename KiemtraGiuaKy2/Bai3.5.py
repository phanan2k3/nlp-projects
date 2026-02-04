import gensim
from gensim.models import Word2Vec

# Dữ liệu mẫu (tách thành danh sách từ)
sentences = [
    ["she", "sees", "a", "rabbit"],
    ["man", "eats", "food"]
]

# Huấn luyện mô hình Word2Vec
model = Word2Vec(sentences, vector_size=10, window=3, min_count=1, sg=0)

# In vector biểu diễn của từng từ trong từ vựng
for word in model.wv.index_to_key:
    print(f"Vector của từ '{word}':\n", model.wv[word])







from gensim.models import Word2Vec

# Dữ liệu mẫu
sentences = [
    ["she", "sees", "a", "rabbit"],
    ["man", "eats", "food"],
    ["rabbit", "eats", "food"]
]

# Huấn luyện mô hình Word2Vec
model = Word2Vec(sentences, vector_size=10, window=3, min_count=1, sg=0)

# Chọn từ cần biểu diễn
word = "rabbit"

# Kiểm tra xem từ có trong từ vựng không và in vector
if word in model.wv:
    print(f"Vector của từ '{word}':\n", model.wv[word])
else:
    print(f"Từ '{word}' không có trong từ vựng.")
