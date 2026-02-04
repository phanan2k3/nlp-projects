import nltk
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import CountVectorizer
import numpy as np

# Câu mẫu
S1 = 'she sees a rabbit'
S2 = 'man eats food'

documents = [S1, S2]

# ----- Phần a: Biểu diễn bằng Bag of Words -----
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(documents)
print("Bag of Words cho tất cả câu:")
print(X.toarray())  # Vector BoW của tất cả câu
print("Từ vựng:", vectorizer.get_feature_names_out())

# BoW với vector nhị phân
vectorizer_binary = CountVectorizer(binary=True)
X_binary = vectorizer_binary.fit_transform(documents)
print("\nBag of Words với vector nhị phân:")
print(X_binary.toarray())


from sklearn.feature_extraction.text import CountVectorizer

# Một câu duy nhất
sentence = ["she sees a rabbit"]

# Biểu diễn bằng Bag of Words
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(sentence)

print("Bag of Words vector:")
print(X.toarray())  
print("Từ vựng:", vectorizer.get_feature_names_out())

import nltk
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import CountVectorizer
import numpy as np

# Câu mẫu mới
documents = ["Dog bites man.", "Man bites dog.", "Dog eats meat.", "Man eats food."]

# Tiền xử lý văn bản: chuyển thành chữ thường, loại bỏ dấu chấm
processed_docs = [doc.lower().replace(".", "") for doc in documents]

# ----- Phần a: Biểu diễn bằng Bag of Words -----
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(processed_docs)
print("Bag of Words cho tất cả câu:")
print(X.toarray())  # Vector BoW của tất cả câu
print("Từ vựng:", vectorizer.get_feature_names_out())

# BoW với vector nhị phân
vectorizer_binary = CountVectorizer(binary=True)
X_binary = vectorizer_binary.fit_transform(processed_docs)
print("\nBag of Words với vector nhị phân:")
print(X_binary.toarray())

