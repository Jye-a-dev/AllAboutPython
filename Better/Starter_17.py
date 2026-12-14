# Tiền xử lý (Pre-processing)
height = int(input("Nhập chiều cao tam giác h: "))

# xử lý (Processing)
triangle_lines = []
if height > 0:
    for row_idx in range(1, height + 1):
        stars = ""
        for _ in range(row_idx):
            stars += "* "
        triangle_lines.append(stars.rstrip())

multiplication_lines = []
for i in range(2, 10):
    multiplication_lines.append(f"--- Bảng cửu chương {i} ---")
    for j in range(1, 11):
        multiplication_lines.append(f"{i} x {j} = {i * j}")

# xuất kết quả (Output)
if height <= 0:
    print("Chiều cao h phải là số nguyên dương (h > 0) để vẽ tam giác.")
else:
    print(f"Tam giác vuông cân chiều cao {height}:")
    print("\n".join(triangle_lines))

print("\nBảng cửu chương từ 2 đến 9:")
print("\n".join(multiplication_lines))
