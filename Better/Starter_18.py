# Tiền xử lý (Pre-processing)
n = int(input("Nhập số nguyên dương n: "))

# xử lý (Processing)
import math


def is_prime(num):
    if num < 2:
        return False
    for divisor in range(2, math.isqrt(num) + 1):
        if num % divisor == 0:
            return False
    return True


is_valid = n > 0
n_is_prime = is_prime(n) if is_valid else False
divisors = [i for i in range(1, n + 1) if n % i == 0] if is_valid else []
primes_up_to_n = [num for num in range(2, n + 1) if is_prime(num)] if is_valid else []

# xuất kết quả (Output)
if not is_valid:
    print("Giá trị n không hợp lệ! Vui lòng nhập số nguyên dương (n > 0).")
else:
    if n_is_prime:
        print(f"{n} LÀ số nguyên tố.")
    else:
        print(f"{n} KHÔNG phải số nguyên tố.")
    print(f"Các ước số của {n}: {divisors}")
    print(f"Các số nguyên tố <= {n}: {primes_up_to_n}")
