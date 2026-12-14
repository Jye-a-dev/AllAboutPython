# Tiền xử lý (Pre-processing)
total_positive = 0.0
positive_count = 0

# xử lý (Processing)
while True:
    raw_value = input("Nhập một số (nhập 0 để dừng): ").strip()
    try:
        number = float(raw_value)
    except ValueError:
        continue

    if number == 0:
        break
    if number < 0:
        continue

    total_positive += number
    positive_count += 1

# xuất kết quả (Output)
print(f"Số lượng số dương hợp lệ đã nhập: {positive_count}")
print(f"Tổng các số dương đã nhập là: {total_positive:g}")
