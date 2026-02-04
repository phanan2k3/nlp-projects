import numpy as np

# Tạo từ vựng (giả sử có sẵn)
vocab = {'she': 0, 'sees': 1, 'a': 2, 'rabbit': 3}

# Hàm chuyển đổi từ sang One-Hot Encoding
def one_hot_word(word, vocab):
    onehot_vector = np.zeros(len(vocab))
    if word in vocab:
        onehot_vector[vocab[word]] = 1
    return onehot_vector

# Biểu diễn từ "rabbit"
word_vector = one_hot_word("rabbit", vocab)
print("One-Hot Encoding của từ 'rabbit':", word_vector)


import numpy as np

# Câu cần mã hóa
sentence = "she sees a rabbit"

# Xây dựng từ vựng
vocab = {word: idx for idx, word in enumerate(sorted(set(sentence.split())))}

# Hàm chuyển đổi câu sang One-Hot Encoding
def one_hot_sentence(sentence, vocab):
    onehot_vector = np.zeros(len(vocab))
    for word in sentence.split():
        if word in vocab:
            onehot_vector[vocab[word]] = 1
    return onehot_vector

# Biểu diễn câu "she sees a rabbit"
sentence_vector = one_hot_sentence(sentence, vocab)
print("One-Hot Encoding của câu:", sentence_vector)


import numpy as np
from sklearn.feature_extraction.text import CountVectorizer

# Dữ liệu mẫu (1 từ)
word = ["rabbit"]

# Khởi tạo CountVectorizer
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(word)

print("Bag of Words cho từ 'rabbit':", X.toarray())
print("Từ vựng:", vectorizer.get_feature_names_out())


import numpy as np
from sklearn.feature_extraction.text import CountVectorizer

# Dữ liệu mẫu (1 câu)
sentence = ["she sees a rabbit"]

# Khởi tạo CountVectorizer
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(sentence)

print("Bag of Words cho câu:", X.toarray())
print("Từ vựng:", vectorizer.get_feature_names_out())
