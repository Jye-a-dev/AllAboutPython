# Tiền xử lý (Pre-processing)
a = float(input("Nhập hệ số a: "))
b = float(input("Nhập hệ số b: "))
c = float(input("Nhập hệ số c: "))

# xử lý (Processing)
import math

if a == 0:
    if b == 0:
        if c == 0:
            result_message = "Phương trình có vô số nghiệm."
        else:
            result_message = "Phương trình vô nghiệm."
    else:
        x = -c / b
        x = 0.0 if x == 0 else x
        result_message = f"Phương trình bậc nhất có nghiệm duy nhất: x = {x:g}"
else:
    delta = b ** 2 - 4 * a * c
    if delta < 0:
        result_message = "Phương trình bậc hai vô nghiệm thực (delta < 0)."
    elif delta == 0:
        x = -b / (2 * a)
        x = 0.0 if x == 0 else x
        result_message = f"Phương trình bậc hai có nghiệm kép: x1 = x2 = {x:g}"
    else:
        sqrt_delta = math.sqrt(delta)
        x1 = (-b + sqrt_delta) / (2 * a)
        x2 = (-b - sqrt_delta) / (2 * a)
        x1 = 0.0 if x1 == 0 else x1
        x2 = 0.0 if x2 == 0 else x2
        result_message = f"Phương trình bậc hai có 2 nghiệm phân biệt: x1 = {x1:g}, x2 = {x2:g}"

# xuất kết quả (Output)
print(result_message)
