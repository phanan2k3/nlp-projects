import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
import string

# Dữ liệu mẫu
sentences = [
    "I am a rabbit", 
    "I live in a hatch", 
    "I have a fluffy short tail and I have long ears"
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


# cho D1, D2, D3 biểu diễn D1 bằng phương pháp TF-IDF
D1 = "I am a rabbit"
D2 = "I live in a hatch"
D3 = "I have a fluffy short tail and I have long ears"
D1_rep = tfidf.transform([D1])
print("TF-IDF representation for D1:", D1_rep.toarray())    