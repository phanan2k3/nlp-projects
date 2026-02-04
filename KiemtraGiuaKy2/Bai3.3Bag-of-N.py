from sklearn.feature_extraction.text import CountVectorizer

# Dữ liệu mẫu
documents = ["she sees a rabbit", "man eats food"]

# Xử lý văn bản (chuyển thành chữ thường)
processed_docs = [doc.lower() for doc in documents]

# Sử dụng CountVectorizer với n-grams (unigram, bigram, trigram)
count_vect = CountVectorizer(ngram_range=(1, 3))

# Xây dựng BoW representation
bow_rep = count_vect.fit_transform(processed_docs)

# Xem từ vựng đã được tạo
print("Our vocabulary:", count_vect.vocabulary_)

# Biểu diễn BoW cho từng câu
print("BoW representation for 'she sees a rabbit':", bow_rep[0].toarray())
print("BoW representation for 'man eats food':", bow_rep[1].toarray())

# Kiểm tra với một câu mới
temp = count_vect.transform(["rabbit eats food"])
print("BoW representation for 'rabbit eats food':", temp.toarray())
