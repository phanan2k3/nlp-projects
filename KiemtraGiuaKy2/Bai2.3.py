import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer

# nltk.download('punkt')  # Để tách từ

# Dữ liệu mẫu
sentences = [
    "I enjoy listening to music",
    "Music helps me relax",
    "I like relaxing on weekends"
]

# Khởi tạo stemmer
stemmer = PorterStemmer()

# Tạo danh sách từ vựng
vocab = set()  # Sử dụng set để tránh trùng lặp
for sentence in sentences:
    words = word_tokenize(sentence.lower())  # Tách từ và chuyển thành chữ thường
    vocab.update(words)

# Chuyển thành danh sách và sắp xếp
vocab_list = sorted(list(vocab))

# In danh sách từ vựng và từ gốc (stemmed form)
print("Danh sách từ vựng và từ gốc:")
print("{:<15} {:<15}".format("Từ gốc", "Stemmed"))
print("-" * 30)
for word in vocab_list:
    stemmed_word = stemmer.stem(word)
    print("{:<15} {:<15}".format(word, stemmed_word))
