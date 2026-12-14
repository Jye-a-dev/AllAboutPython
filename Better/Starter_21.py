# Tiền xử lý (Pre-processing)
raw_items = input("Nhập dãy số nguyên (cách nhau bởi dấu cách): ").split()

# xử lý (Processing)
numbers = []
for item in raw_items:
    numbers.append(int(item))

initial_numbers = numbers.copy()
first_removed = numbers.pop(0) if numbers else None
last_removed = numbers.pop() if numbers else None

mid_index = len(numbers) // 2
numbers.insert(mid_index, 99)

# xuất kết quả (Output)
print("Danh sách ban đầu:", initial_numbers)
if first_removed is not None:
    print("Phần tử đầu đã xóa:", first_removed)
else:
    print("Danh sách rỗng nên không có phần tử đầu để xóa.")
if last_removed is not None:
    print("Phần tử cuối đã xóa:", last_removed)
else:
    print("Không còn phần tử cuối để xóa.")
print("Danh sách sau khi chèn 99 vào giữa:", numbers)
