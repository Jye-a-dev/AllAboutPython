# Tiền xử lý (Pre-processing)
a = int(input("Nhập số nguyên a: "))
b = int(input("Nhập số nguyên b: "))

# xử lý (Processing)
larger = a if a >= b else b
parity_a = "Chẵn" if a % 2 == 0 else "Lẻ"

# xuất kết quả (Output)
print(f"Số lớn hơn trong {a} và {b} là: {larger}")
print(f"Số a ({a}) là số: {parity_a}")
