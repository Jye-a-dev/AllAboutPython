# Tiền xử lý (Pre-processing)
numbers = [12, 25, 7, 40, 16]
file_path = "numbers.txt"

# xử lý (Processing)
with open(file_path, "w", encoding="utf-8") as file:
    for number in numbers:
        file.write(f"{number}\n")

read_numbers = []
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        stripped = line.strip()
        if stripped:
            read_numbers.append(int(stripped))

total_sum = sum(read_numbers)

# xuất kết quả (Output)
print(f"Đã ghi {len(numbers)} số nguyên vào file '{file_path}': {numbers}")
print(f"Các số đọc lại từ file '{file_path}': {read_numbers}")
print(f"Tổng các số vừa lưu là: {total_sum}")
