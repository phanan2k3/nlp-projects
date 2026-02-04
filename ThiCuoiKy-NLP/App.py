import tkinter as tk
from tkinter import messagebox, scrolledtext
from predictor import Predictor
from dataset.add_noise import SynthesizeData
import nltk


class SpellingCorrectionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Chương trình sửa lỗi chính tả tiếng Việt")
        self.root.geometry("800x500")
        self.root.configure(bg="#f0f0f0")

        nltk.download('punkt')
        self.model = Predictor(weight_path='D:\\1_Learning\\ToSchool\\HK8_CONGNGHETHONGTIN\\Xulyngonngutunhien\\ThiCuoiKy-NLP\\weights\\seq2seq_noatt.pth', have_att=True)
        self.synther = SynthesizeData()

        self.create_widgets()

    def create_widgets(self):
        tk.Label(self.root, text="Nhập văn bản:", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)

        self.text_input = scrolledtext.ScrolledText(self.root, width=90, height=6, font=("Arial", 12))
        self.text_input.pack()

        button_frame = tk.Frame(self.root, bg="#f0f0f0")
        button_frame.pack(pady=10)

        btn_correct = tk.Button(button_frame, text="Sửa lỗi", command=self.correct_text, width=20, bg="#4CAF50", fg="white")
        btn_correct.grid(row=0, column=0, padx=10)

        btn_add_noise = tk.Button(button_frame, text="Thêm nhiễu + Sửa lỗi", command=self.add_noise_and_correct, width=20, bg="#2196F3", fg="white")
        btn_add_noise.grid(row=0, column=1, padx=10)

        tk.Label(self.root, text="Kết quả:", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=5)
        self.text_result = scrolledtext.ScrolledText(self.root, width=90, height=8, font=("Arial", 12), state="disabled")
        self.text_result.pack()

    def correct_text(self):
        input_text = self.text_input.get("1.0", tk.END).strip()
        if not input_text:
            messagebox.showwarning("Thông báo", "Vui lòng nhập văn bản.")
            return

        corrected = self.model.spelling_correct(input_text)
        self.display_result(input_text, corrected)

    def add_noise_and_correct(self):
        input_text = self.text_input.get("1.0", tk.END).strip()
        if not input_text:
            messagebox.showwarning("Thông báo", "Vui lòng nhập văn bản.")
            return

        noisy = self.synther.add_noise(input_text, percent_err=0.3)
        corrected = self.model.spelling_correct(noisy)
        self.display_result(noisy, corrected)

    def display_result(self, noisy_text, corrected_text):
        self.text_result.configure(state="normal")
        self.text_result.delete("1.0", tk.END)
        self.text_result.insert(tk.END, f"Câu nhiễu:\n{noisy_text}\n\n")
        self.text_result.insert(tk.END, f"Kết quả sửa:\n{corrected_text}")
        self.text_result.configure(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = SpellingCorrectionApp(root)
    root.mainloop()
