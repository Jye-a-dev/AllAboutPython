# Tiền xử lý (Pre-processing)
password = input("Nhập mật khẩu cần kiểm tra: ")

# xử lý (Processing)
has_min_length = len(password) >= 8
has_digit = any(ch.isdigit() for ch in password)
has_alpha = any(ch.isalpha() for ch in password)
space_count = password.count(" ")
first_space_index = password.find(" ")
is_valid = has_min_length and has_digit and has_alpha

# xuất kết quả (Output)
print(f"Độ dài >= 8 ký tự: {'Đạt' if has_min_length else 'Chưa đạt'} ({len(password)} ký tự)")
print(f"Chứa ít nhất 1 chữ số: {'Đạt' if has_digit else 'Chưa đạt'}")
print(f"Chứa ít nhất 1 chữ cái: {'Đạt' if has_alpha else 'Chưa đạt'}")
if first_space_index != -1:
    print(f"Lưu ý: Mật khẩu có {space_count} khoảng trắng (đầu tiên ở vị trí {first_space_index}).")
if is_valid:
    print("Kết luận: Mật khẩu HỢP LỆ.")
else:
    print("Kết luận: Mật khẩu KHÔNG HỢP LỆ.")
