import numpy as np

# Câu mẫu
sentences = [
    "she sees a rabbit",
    "man eats food"
]

# Xây dựng từ vựng (tất cả từ xuất hiện trong tập câu)
all_words = sorted(set(" ".join(sentences).split()))
vocab = {word: idx for idx, word in enumerate(all_words)}

print("Từ vựng:", vocab)

# Hàm chuyển đổi văn bản sang One-Hot Encoding
def get_onehot_vector(sentence):
    onehot_encoded = np.zeros(len(vocab))
    for word in sentence.split():
        if word in vocab:
            onehot_encoded[vocab[word]] = 1
    return onehot_encoded

# Chuyển đổi từng câu thành One-Hot Encoding
onehot_matrix = np.array([get_onehot_vector(sentence) for sentence in sentences])

# In kết quả
print("\nOne-Hot Encoding Matrix:")
print(onehot_matrix)

import numpy as np

# Câu mẫu
S1 = 'she sees a rabbit'

# Xây dựng từ vựng
vocab = {word: idx for idx, word in enumerate(sorted(set(S1.split())))}
print("Từ vựng:", vocab)

# Hàm chuyển đổi văn bản sang One-Hot Encoding
def get_onehot_vector(sentence):
    onehot_encoded = np.zeros(len(vocab))
    for word in sentence.split():
        if word in vocab:
            onehot_encoded[vocab[word]] = 1
    return onehot_encoded

# Chuyển đổi câu sang One-Hot Encoding
onehot_vector = get_onehot_vector(S1)

# In kết quả
print("\nOne-Hot Encoding Vector:")
print(onehot_vector)
