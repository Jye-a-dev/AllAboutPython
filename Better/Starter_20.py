# Tiền xử lý (Pre-processing)
n = int(input("Nhập số nguyên dương n: "))

# xử lý (Processing)
is_valid = n > 0
digit_sum = 0
reversed_num = 0
digit_count = 0
armstrong_sum = 0
is_armstrong = False

if is_valid:
    temp = n
    while temp > 0:
        digit = temp % 10
        digit_sum += digit
        reversed_num = reversed_num * 10 + digit
        digit_count += 1
        temp //= 10

    temp = n
    while temp > 0:
        digit = temp % 10
        armstrong_sum += digit ** digit_count
        temp //= 10

    is_armstrong = armstrong_sum == n

# xuất kết quả (Output)
if not is_valid:
    print("Giá trị n không hợp lệ! Vui lòng nhập số nguyên dương (n > 0).")
else:
    print(f"Tổng các chữ số của {n} là: {digit_sum}")
    print(f"Số đảo ngược của {n} là: {reversed_num}")
    if is_armstrong:
        print(f"{n} LÀ số Armstrong.")
    else:
        print(f"{n} KHÔNG phải số Armstrong.")
