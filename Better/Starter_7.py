# Tiền xử lý (Pre-processing)
name = input("Nhập họ tên: ")

# xử lý (Processing)
normalized_name = " ".join(name.strip().split()).title()

# xuất kết quả (Output)
print(normalized_name)
