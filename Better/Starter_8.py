# Tiền xử lý (Pre-processing)
sentence = input("Nhập một câu có nhiều khoảng trắng: ")

# xử lý (Processing)
words = sentence.split()
normalized_sentence = " ".join(words)

# xuất kết quả (Output)
if normalized_sentence:
    print("Chuỗi sau khi chuẩn hóa:", normalized_sentence)
else:
    print("Chuỗi rỗng, không có từ nào.")
