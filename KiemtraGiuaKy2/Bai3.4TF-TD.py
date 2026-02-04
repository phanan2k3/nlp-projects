import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
import string

# Dữ liệu mẫu
sentences = [
    "she sees a rabbit",
    "man eats food"
]

# Tiền xử lý văn bản
processed_sentences = [sentence.lower() for sentence in sentences]

# Khởi tạo TF-IDF Vectorizer
tfidf = TfidfVectorizer()
tfidf_matrix = tfidf.fit_transform(processed_sentences)

# In giá trị IDF cho từng từ
print("IDF cho tất cả từ trong từ vựng:", tfidf.idf_)
print("-" * 10)

# In danh sách từ vựng
print("Danh sách từ vựng:", tfidf.get_feature_names_out())
print("-" * 10)

# In ma trận TF-IDF của các câu
print("TF-IDF representation cho các câu:\n", tfidf_matrix.toarray())