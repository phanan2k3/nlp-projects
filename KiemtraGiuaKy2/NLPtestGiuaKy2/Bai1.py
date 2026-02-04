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
#nltk.download('punkt')
#nltk.download('stopwords')
#nltk.download('wordnet')
#nltk.download('averaged_perceptron_tagger_eng')

''' Viet doan text sau và tim tat ca URL: Thong tin tuyen sinh nganh <a href="http://udn.vn/cntt.html"> Cong nghe thong tin </a> hoac DT <b> 0123456789</b> '''

text = "Thông tin tuyển sinh ngành <a href=\"http://udn.vn/cntt.html\"> Công nghe thông tin </a>. Lien he Tu van <a href=\"http://udn.vn/contact.php\"> Tai day </a> hoặc SDT <b> 0123456789 </b>"  

# Tìm URL

url_pattern = r'(https?://[^\s]+)'
urls = re.findall(url_pattern, text)

print("URLs:", urls)

# su dung Regular Expression de xoa tat ca URL trong doan text
#text_no_url = re.sub(url_pattern, '', text)
#print("Không URL:", text_no_url)

# sử dụng Regular Expression để xóa tất cả các thẻ HTML trong đoạn text
html_pattern = r'<.*?>'
text_no_html = re.sub(html_pattern, '', text)
print("Không HTML:", text_no_html)