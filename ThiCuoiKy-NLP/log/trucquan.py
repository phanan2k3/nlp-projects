import matplotlib.pyplot as plt

valid_loss_list = []
acc_full_seq_list = []
acc_per_char_list = []
iters = []

with open(r"D:\1_Learning\ToSchool\HK8_CONGNGHETHONGTIN\Xulyngonngutunhien\ThiCuoiKy-NLP\log\loger_1.log", "r", encoding="utf-8") as f:
    for line in f:
        if "valid loss" in line:
            try:
                parts = line.strip().split(" - ")
                iter_num = int(parts[0].split(":")[1].strip())
                loss = float(parts[1].split(": ")[1])
                acc_full = float(parts[2].split(": ")[1])
                acc_char = float(parts[3].split(": ")[1])
                
                iters.append(iter_num)
                valid_loss_list.append(loss)
                acc_full_seq_list.append(acc_full)
                acc_per_char_list.append(acc_char)
            except Exception as e:
                print("Lỗi khi xử lý dòng:", line)
                continue

# Vẽ biểu đồ
plt.figure(figsize=(12, 6))

# Loss
plt.subplot(1, 2, 1)
plt.plot(iters, valid_loss_list, label='Valid Loss', color='red')
plt.xlabel("Iteration")
plt.ylabel("Loss")
plt.title("Validation Loss")
plt.grid(True)
plt.legend()

# Accuracy
plt.subplot(1, 2, 2)
plt.plot(iters, acc_full_seq_list, label='Full Sequence Accuracy', color='blue')
plt.plot(iters, acc_per_char_list, label='Per Char Accuracy', color='green')
plt.xlabel("Iteration")
plt.ylabel("Accuracy")
plt.title("Validation Accuracy")
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()
