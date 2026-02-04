# chueyern tat ca thanh chu thuong
# xoa dau cham
documents = ["Dog bites man.", "Man bites dog.", "Dog eats meat.", "Man eats food."]
processed_docs = [doc.lower().replace(".","") for doc in documents]
processed_docs

#Build the vocabulary (duyet qua tung cau neu tu chua co trong tu vung, them vao voi so thu tu )
vocab = {}
count = 0
for doc in processed_docs:
    for word in doc.split():
        if word not in vocab:
            count = count +1
            vocab[word] = count
print(vocab)

#Get one hot representation for any string based on this vocabulary. 
#If the word exists in the vocabulary, its representation is returned. 
#If not, a list of zeroes is returned for that word. 
# chuyen van ban thanh one-hot encoding
# 1. tao ra 1 list chua cac so 0 co do dai = so tu vung
# 2. duyet qua tung tu trong van ban, neu tu do co trong tu vung thi gan gia tri 1 tai vi tri tuong ung trong list
def get_onehot_vector(somestring):
    onehot_encoded = []
    for word in somestring.split():
        temp = [0]*len(vocab)
        if word in vocab:
            temp[vocab[word]-1] = 1 # -1 is to take care of the fact indexing in array starts from 0 and not 1
        onehot_encoded.append(temp)
    return onehot_encoded

print(processed_docs[1])
get_onehot_vector(processed_docs[1]) #one hot representation for a text from our corpus.

# ma hoa cua moi khong co trong tu vung 
get_onehot_vector("man and dog are good") 
#one hot representation for a random text, using the above vocabulary

get_onehot_vector("man and man are good") 