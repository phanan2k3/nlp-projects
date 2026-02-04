import re
import string
import nltk
from nltk import word_tokenize
from nltk.corpus import stopwords

# # Tải dữ liệu cần thiết từ nltk nếu chưa có
# nltk.download('punkt')
# nltk.download('stopwords')

# Dữ liệu mẫu chứa nhiều email và số điện thoại
text = "Today is 03/26/2025!!! Isn't it?? hieulv.21ad@vku.udn.vn, user123@gmail.com and 0399824061, 01232134, +1-800-123-4567."

# 1. Trích xuất thông tin bằng regex
date_pattern = r'\b\d{1,2}/\d{1,2}/\d{4}\b'  # Hỗ trợ cả MM/DD/YYYY và DD/MM/YYYY
email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'  # Email chuẩn
phone_pattern = r'\b(?:\+1[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b'  # Số điện thoại có dấu gạch, dấu cách

# Tìm tất cả kết quả khớp
dates = re.findall(date_pattern, text)
emails = re.findall(email_pattern, text)
phones = re.findall(phone_pattern, text)

print("Ngày tháng:", dates if dates else "Không tìm thấy")
print("Mail:", emails if emails else "Không tìm thấy")
print("Số điện thoại:", phones if phones else "Không tìm thấy")

# 2. Xóa ký tự đặc biệt (giữ chữ, số, khoảng trắng)
no_special = re.sub(r'[^\w\s]', '', text)
print("Đã xóa ký tự đặc biệt:", no_special)

# 3. Xóa khoảng trắng thừa
no_extra_space = re.sub(r'\s+', ' ', no_special).strip()
print("Đã xóa khoảng trắng thừa:", no_extra_space)

# 4. Tách từ và loại bỏ stopwords tiếng Anh
stopwords_en = set(stopwords.words('english'))  # Danh sách stopwords
tokenized = word_tokenize(no_extra_space)  # Tách từ
filtered_text = [word for word in tokenized if word.lower() not in stopwords_en]  # Loại bỏ stopwords

print("Sau khi loại bỏ stopwords:", filtered_text)