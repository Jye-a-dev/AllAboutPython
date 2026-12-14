# Tiền xử lý (Pre-processing)
raw_items = input("Nhập danh sách số nguyên (cách nhau bởi dấu cách): ").split()
numbers = [int(item) for item in raw_items]

# xử lý (Processing)
min_val = None
max_val = None
second_max = None

if numbers:
    min_val = numbers[0]
    max_val = numbers[0]
    for num in numbers:
        if num < min_val:
            min_val = num
        if num > max_val:
            second_max = max_val
            max_val = num
        elif num != max_val and (second_max is None or num > second_max):
            second_max = num

positive_numbers = [num for num in numbers if num > 0]

# xuất kết quả (Output)
if not numbers:
    print("Danh sách rỗng, không thể tìm Min, Max và giá trị lớn thứ hai.")
else:
    print("Danh sách ban đầu:", numbers)
    print(f"Giá trị nhỏ nhất (Min): {min_val}")
    print(f"Giá trị lớn nhất (Max): {max_val}")
    if second_max is not None:
        print(f"Giá trị lớn thứ hai: {second_max}")
    else:
        print("Không có giá trị lớn thứ hai phân biệt (các phần tử đều bằng nhau hoặc chỉ có 1 phần tử).")
    print("Danh sách các số dương:", positive_numbers)
