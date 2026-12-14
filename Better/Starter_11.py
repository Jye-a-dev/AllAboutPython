# Tiền xử lý (Pre-processing)
score = float(input("Nhập điểm số (hệ 10): "))

# xử lý (Processing)
is_valid = 0 <= score <= 10
if not is_valid:
    grade = None
elif score >= 8.5:
    grade = "A"
elif score >= 7.0:
    grade = "B"
elif score >= 5.5:
    grade = "C"
elif score >= 4.0:
    grade = "D"
else:
    grade = "F"

# xuất kết quả (Output)
if is_valid:
    print(f"Điểm số {score:g} tương ứng với xếp loại: {grade}")
else:
    print("Điểm số không hợp lệ! Vui lòng nhập điểm trong khoảng từ 0 đến 10.")
