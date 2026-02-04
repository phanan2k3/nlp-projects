import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

print("here")

import torch
import torch.nn as nn
from seq2seq import Seq2Seq  # File này cần chứa Encoder, Attention, Decoder, Seq2Seq bạn đã định nghĩa

# ==== CẤU HÌNH ====
DEVICE = 'cpu'
ENC_EMB_DIM = 256
DEC_EMB_DIM = 256
ENC_HID_DIM = 512
DEC_HID_DIM = 512
ENC_DROPOUT = 0.5
DEC_DROPOUT = 0.5

CHECKPOINT = "D:\\1_Learning\\ToSchool\\HK8_CONGNGHETHONGTIN\\Xulyngonngutunhien\\ThiCuoiKy-NLP\\checkpoint\\seq2seq_checkpoint1.pth"

# ==== LOAD MODEL VÀ CHECKPOINT ====
def load_model_and_print_metrics(checkpoint_path):
    # Load checkpoint
    checkpoint = torch.load(checkpoint_path, map_location=torch.device(DEVICE))

    # In thông tin loss và accuracy nếu có
    print("==== CHECKPOINT INFORMATION ====")
    for key in checkpoint.keys():
        if 'loss' in key.lower() or 'acc' in key.lower():
            print(f"{key}: {checkpoint[key]}")
    print("================================")

    # Các thông số đầu vào cần thiết
    input_dim = checkpoint.get('input_dim', 1000)
    output_dim = checkpoint.get('output_dim', 1000)

    # Khởi tạo mô hình
    model = Seq2Seq(
        input_dim=input_dim,
        output_dim=output_dim,
        encoder_embbeded=ENC_EMB_DIM,
        decoder_embedded=DEC_EMB_DIM,
        encoder_hidden=ENC_HID_DIM,
        decoder_hidden=DEC_HID_DIM,
        encoder_dropout=ENC_DROPOUT,
        decoder_dropout=DEC_DROPOUT
    ).to(DEVICE)

    # Load state_dict
    model.load_state_dict(checkpoint['model_state_dict'], strict=False)
    model.eval()

    print("✅ Mô hình đã được load thành công.")

    return model

if __name__ == '__main__':
    model = load_model_and_print_metrics(CHECKPOINT)
