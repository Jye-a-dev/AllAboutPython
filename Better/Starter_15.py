# Tiền xử lý (Pre-processing)
n = int(input("Nhập số nguyên không âm n: "))

# xử lý (Processing)
is_valid = n >= 0
even_sum = 0
factorial = 1

if is_valid:
    for num in range(2, n + 1, 2):
        even_sum += num
    for num in range(1, n + 1):
        factorial *= num

# xuất kết quả (Output)
if not is_valid:
    print("Giá trị n không hợp lệ! Vui lòng nhập số nguyên không âm (n >= 0).")
else:
    print(f"Tổng các số chẵn từ 1 đến {n} là: {even_sum}")
    print(f"Giai thừa {n}! = {factorial}")
