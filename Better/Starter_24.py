# Tiền xử lý (Pre-processing)
seq_a = input("Nhập dãy phần tử thứ nhất (cách nhau bởi dấu cách): ").split()
seq_b = input("Nhập dãy phần tử thứ hai (cách nhau bởi dấu cách): ").split()

# xử lý (Processing)
set_a = set(seq_a)
set_b = set(seq_b)

union_set = set_a | set_b
intersection_set = set_a & set_b
diff_a_b = set_a - set_b
diff_b_a = set_b - set_a

# xuất kết quả (Output)
print("Tập hợp A (đã khử trùng lặp):", set_a)
print("Tập hợp B (đã khử trùng lặp):", set_b)
print("Phép hợp (A | B):", union_set)
print("Phép giao (A & B):", intersection_set)
print("Phép hiệu (A - B):", diff_a_b)
print("Phép hiệu (B - A):", diff_b_a)
