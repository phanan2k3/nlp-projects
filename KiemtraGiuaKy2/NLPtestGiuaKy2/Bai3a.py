from sklearn.feature_extraction.text import CountVectorizer

# Dữ liệu mẫu
documents = ["I am a rabbit", "I live in a hatch", "I have a fluffy short tail and I have long ears"]

# Xử lý văn bản (chuyển thành chữ thường)
processed_docs = [doc.lower() for doc in documents]

# Sử dụng CountVectorizer với n-grams (unigram, bigram, trigram)
count_vect = CountVectorizer(ngram_range=(1, 2))

# Xây dựng BoW representation
bow_rep = count_vect.fit_transform(processed_docs)

# Xem từ vựng đã được tạo
print("Our vocabulary:", count_vect.vocabulary_)

# Biểu diễn BoW cho từng câu
print("BoW representation for 'I have a fluffy short tail and I have long ears':", bow_rep[2].toarray())
#print("BoW representation for 'man eats food':", bow_rep[1].toarray())

# Kiểm tra với một câu mới
#temp = count_vect.transform(["rabbit eats food"])
#print("BoW representation for 'rabbit eats food':", temp.toarray())

# Cho D1 = I am a rabbit
# D2 = I live in a hatch
# D3 = I have a fluffy short tail and I have long ears
# biểu diễn D3 bằng phương pháp Bag of N-Grams (N = 2)
D1 = "I am a rabbit"
D2 = "I live in a hatch"
D3 = "I have a fluffy short tail and I have long ears"
# biểu diễn D3 bằng phương pháp Bag of N-Grams (N = 2)
D3_rep = count_vect.transform([D3])
# In biểu diễn  của D3

print("BoW representation for D3 (with N = 2):", D3_rep.toarray())