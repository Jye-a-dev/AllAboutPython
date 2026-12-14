# Tiền xử lý (Pre-processing)
a = int(input("Nhập số nguyên dương a: "))
b = int(input("Nhập số nguyên dương b: "))
n = int(input("Nhập số lượng phần tử Fibonacci n: "))

# xử lý (Processing)
is_valid_ab = a > 0 and b > 0
is_valid_n = n >= 0

gcd = None
lcm = None
if is_valid_ab:
    x, y = a, b
    while y != 0:
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd

fibonacci = []
if is_valid_n:
    f_prev, f_curr = 0, 1
    for _ in range(n):
        fibonacci.append(f_prev)
        f_prev, f_curr = f_curr, f_prev + f_curr

# xuất kết quả (Output)
if is_valid_ab:
    print(f"Ước chung lớn nhất (UCLN) của {a} và {b} là: {gcd}")
    print(f"Bội chung nhỏ nhất (BCNN) của {a} và {b} là: {lcm}")
else:
    print("a và b phải là các số nguyên dương (> 0) để tính UCLN và BCNN.")

if is_valid_n:
    print(f"{n} số đầu tiên của dãy Fibonacci: {fibonacci}")
else:
    print("Số phần tử n phải là số nguyên không âm (>= 0).")
