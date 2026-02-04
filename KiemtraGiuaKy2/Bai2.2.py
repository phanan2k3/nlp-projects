# Import các thư viện cần thiết
import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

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

# Tạo danh sách từ vựng
vocab = set()  # Sử dụng set để tránh trùng lặp
for sentence in sentences:
    words = word_tokenize(sentence.lower())  # Tách từ và chuyển thành chữ thường
    vocab.update(words)

# Chuyển thành danh sách và sắp xếp
vocab_list = sorted(list(vocab))

# In danh sách từ vựng và từ gốc (lemmatized form)
print("Danh sách từ vựng và từ gốc:")
print("{:<15} {:<15}".format("Từ gốc", "Lemmatized"))
print("-" * 30)
for word in vocab_list:
    lemmatized_word = lemmatizer.lemmatize(word, pos='v')  # 'v' là động từ, để xử lý "listening" -> "listen"
    print("{:<15} {:<15}".format(word, lemmatized_word))
    
