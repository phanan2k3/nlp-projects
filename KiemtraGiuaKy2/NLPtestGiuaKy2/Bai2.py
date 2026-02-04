import re
import string
import nltk
from collections import Counter
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from underthesea import word_tokenize as uts_tokenize
from pyvi import ViTokenizer
from num2words import num2words
from nltk.stem import WordNetLemmatizer, PorterStemmer
from langdetect import detect
from underthesea import pos_tag


text = "I am a student in class 2A1. I love to read. I like to read a book with Bill. Bill is a student in class 2A2"

# In ra số có chứa từ trong text ví dụ 2A1, 2A2

def find_classes(text):
    pattern = r'\b(2A\d+)\b'
    return re.findall(pattern, text)
print("Classes:", find_classes(text))

# Tach cau 
print("Tokenized sentences:", sent_tokenize(text))

# Loai bo cac tu stop-words
# bằng thư viện
stop_words = set(stopwords.words('english'))
def remove_stopwords(text):
    words = word_tokenize(text)
    return " ".join([word for word in words if word.lower() not in stop_words])
print("Không stop words:", remove_stopwords(text))

# loại bỏ các từ stop words bằng cách tự định nghĩa danh sách stop words bằng 1 bảng
stop_words = set(["a", "in", "to", "with", "is", "not", "and", "or", "I", "not", "am", "are", "on", "at", "for", "the", "of", "an", "by", "this", "that", "these", "those", "there", "here", "where", "when", "how", "why", "what", "which", "who", "whom", "whose", "my", "your", "his", "her", "its", "our", "their", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"])
def remove_stopwords(text):
    words = word_tokenize(text)
    return " ".join([word for word in words if word.lower() not in stop_words])
print("Không stop words:", remove_stopwords(text))