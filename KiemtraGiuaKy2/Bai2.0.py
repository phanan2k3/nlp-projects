import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
import string

# nltk.download('punkt')  # Để tách từ

# Dữ liệu mẫu
sentences = [
    "I enjoy listening to music",
    "Music helps me relax",
    "I like relaxing on weekends"
]

# Khởi tạo stemmer
stemmer = PorterStemmer()

# Tạo danh sách từ vựng (loại bỏ dấu câu và trùng lặp)
vocab = set()
for sentence in sentences:
    words = word_tokenize(sentence.lower())  # Tách từ và chuyển thành chữ thường
    words = [word for word in words if word not in string.punctuation]  # Loại bỏ dấu câu
    vocab.update(words)

# Chuyển thành danh sách và sắp xếp
vocab_list = sorted(list(vocab))

# In danh sách từ không trùng lặp
print("Danh sách từ không trùng lặp:")
print(vocab_list)
print("-" * 30)

# In danh sách từ vựng và từ gốc (stemmed form)
print("Danh sách từ vựng và từ gốc:")
print("{:<15} {:<15}".format("Từ gốc", "Stemmed"))
print("-" * 30)
for word in vocab_list:
    stemmed_word = stemmer.stem(word)
    print("{:<15} {:<15}".format(word, stemmed_word))

import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
import string

# nltk.download('punkt')  # Để tách từ
# nltk.download('wordnet')  # Để lemmatization

# Dữ liệu mẫu
sentences = [
    "I enjoy listening to music",
    "Music helps me relax",
    "I like relaxing on weekends"
]

# Khởi tạo lemmatizer
lemmatizer = WordNetLemmatizer()

# Tạo danh sách từ vựng (loại bỏ dấu câu và trùng lặp)
vocab = set()
for sentence in sentences:
    words = word_tokenize(sentence.lower())  # Tách từ và chuyển thành chữ thường
    words = [word for word in words if word not in string.punctuation]  # Loại bỏ dấu câu
    vocab.update(words)

# Chuyển thành danh sách và sắp xếp
vocab_list = sorted(list(vocab))

# In danh sách từ không trùng lặp
print("Danh sách từ không trùng lặp:")
print(vocab_list)
print("-" * 30)

# In danh sách từ vựng và từ gốc (lemmatized form)
print("Danh sách từ vựng và từ gốc:")
print("{:<15} {:<15}".format("Từ gốc", "Lemmatized"))
print("-" * 30)
for word in vocab_list:
    lemmatized_word = lemmatizer.lemmatize(word, pos='v')  # 'v' là động từ, để xử lý "listening" -> "listen"
    print("{:<15} {:<15}".format(word, lemmatized_word))
