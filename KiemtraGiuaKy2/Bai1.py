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
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger_eng')

text = "Hôm nay là ngày 25/03/2025! Tôi có một chiếc xe ô tô rất đẹp. Liên hệ: 0987-654-321. 😊"

text = "Hôm nay là ngày 25/03/2025! Tôi có một chiếc xe ô tô rất đẹp. Liên hệ: 0987-654-321. 😊"

# Tìm ngày tháng
dates = re.findall(r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b', text)
print("Ngày tháng:", dates)

# 2. Xóa ký tự đặc biệt
text_no_special = re.sub(r'[^\w\s]', '', text)
print("Không ký tự đặc biệt:", text_no_special)

# 3. Xóa khoảng trắng thừa
text_no_spaces = " ".join(text.split())
print("Không khoảng trắng thừa:", text_no_spaces)

# 4. Xóa số
txt_no_numbers = re.sub(r'\d+', '', text)
print("Không số:", txt_no_numbers)

# 5. Xóa emoji
import emoji
text_no_emoji = emoji.replace_emoji(text, replace="")
print("Không emoji:", text_no_emoji)

# 6. Xóa URL và email
txt_no_url = re.sub(r'https?://\S+|www\.\S+|\S+@\S+', '', text)
print("Không URL/email:", txt_no_url)

# 7. Chuyển thành chữ thường
text_lower = text.lower()
print("Chữ thường:", text_lower)

# 8. Chuẩn hóa dấu tiếng Việt
# (Cần thư viện bổ sung như vncorenlp, nhưng ở đây chỉ demo text không dấu)
def remove_vietnamese_accents(text):
    return text.encode('ascii', 'ignore').decode('utf-8')
print("Không dấu:", remove_vietnamese_accents(text))

# 9. Chuyển đổi viết tắt
dict_abbr = {"ko": "không", "vs": "với"}
def expand_abbr(text):
    words = text.split()
    return " ".join([dict_abbr.get(w, w) for w in words])
print("Viết tắt mở rộng:", expand_abbr(text))

# 10. Chuyển số thành chữ
text_num_to_word = re.sub(r'\d+', lambda x: num2words(int(x.group())), text)
print("Số thành chữ:", text_num_to_word)

# 11. Chuẩn hóa từ đồng nghĩa
synonyms = {"ô tô": "xe hơi"}
def normalize_synonyms(text):
    for word, synonym in synonyms.items():
        text = text.replace(word, synonym)
    return text
print("Từ đồng nghĩa chuẩn hóa:", normalize_synonyms(text))

# 12. Tách từ
print("Tokenized words:", word_tokenize(text))

# 13. Tách câu
print("Tokenized sentences:", sent_tokenize(text))

# 14. Tách từ tiếng Việt
print("Vietnamese Tokenization (underthesea):", uts_tokenize(text))
print("Vietnamese Tokenization (pyvi):", ViTokenizer.tokenize(text))

# 15. Xóa stop words
stop_words = set(stopwords.words('english'))
def remove_stopwords(text):
    words = word_tokenize(text)
    return " ".join([word for word in words if word.lower() not in stop_words])
print("Không stop words:", remove_stopwords(text))

# 16. Giữ lại danh từ
print("Danh từ:", [word for word, pos in nltk.pos_tag(word_tokenize(text)) if pos.startswith('NN')])

# 17. Giữ lại động từ
print("Động từ:", [word for word, pos in nltk.pos_tag(word_tokenize(text)) if pos.startswith('VB')])

# 18. Loại bỏ từ ngắn hơn 3 ký tự
print("Loại bỏ từ ngắn:", " ".join([word for word in word_tokenize(text) if len(word) > 3]))

# 19. Lemmatization
lemmatizer = WordNetLemmatizer()
print("Lemmatization:", " ".join([lemmatizer.lemmatize(word) for word in word_tokenize(text)]))

# 20. Stemming
stemmer = PorterStemmer()
print("Stemming:", " ".join([stemmer.stem(word) for word in word_tokenize(text)]))

# 21. N-grams
from nltk.util import ngrams
def get_ngrams(text, n=2):
    words = word_tokenize(text)
    return list(ngrams(words, n))
print("2-grams:", get_ngrams(text, 2))


# 22. Tìm và thay thế số điện thoại
def find_phone_numbers(text):
    return re.findall(r'\d{3,}', text)
print("Số điện thoại trong văn bản:", find_phone_numbers(text))
text_phone_masked = re.sub(r'\d{3,}', '[PHONE]', text)
print("Số điện thoại ẩn:", text_phone_masked)

# 23. Tìm và thay thế từ nhất định
word_replace_dict = {"Hôm nay": "Ngày hôm nay", "Liên hệ": "Gọi cho tôi"}
def replace_words(text, replace_dict):
    for word, replacement in replace_dict.items():
        text = text.replace(word, replacement)
    return text
print("Thay thế từ:", replace_words(text, word_replace_dict))

# 24. Tìm câu chứa từ khóa
def find_sentences_with_keyword(text, keyword):
    sentences = sent_tokenize(text)
    result = [sentence for sentence in sentences if keyword in sentence]
    return result if result else ["Không có câu chứa từ khóa"]
print("Câu chứa từ khóa 'xe':", find_sentences_with_keyword(text, "xe"))

# 25. Thay thế tên người và ký tự
def replace_names_and_chars(text, name_dict, char_dict):
    for name, replacement in name_dict.items():
        text = re.sub(r'\b' + name + r'\b', replacement, text)
    for char, replacement in char_dict.items():
        text = text.replace(char, replacement)
    return text
name_dict = {"Tôi": "Anh ấy"}
char_dict = {",": ".", "-": " "}
print("Thay thế tên và ký tự:", replace_names_and_chars(text, name_dict, char_dict))

# 27 Nhận dạng ngôn ngữ
def detect_language(text):
    try:
        return detect(text)
    except:
        return "Không xác định"
print("Ngôn ngữ của bài viết:", detect_language(text))

# 28 Đếm số lần xuất hiện của từ
def word_frequency(text):
    words = word_tokenize(text)
    return Counter(words)
print("Tần suất từ:", word_frequency(text))

# 29. Đếm số lần xuất hiện của từ cụ thể
def count_specific_word(text, word):
    words = word_tokenize(text.lower())  # Chuyển về chữ thường để đếm không phân biệt hoa/thường
    count = words.count(word.lower())
    return count if count > 0 else "Không có từ này trong văn bản"
print("Số lần xuất hiện của 'xe':", count_specific_word(text, "xe"))

# 30. Xác định các từ ghép
def detect_compound_words(text):
    words = uts_tokenize(text)  # Trả về danh sách các từ
    return "_".join(words)  # Nối các từ bằng "_"
print("Từ ghép:", detect_compound_words(text))

# 31. Xác định danh từ riêng
from underthesea import pos_tag  # Đảm bảo import đúng
print("Danh từ riêng:", [word for word, pos in pos_tag(text) if pos == "Np"])
