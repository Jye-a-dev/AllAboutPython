# Tiền xử lý (Pre-processing)
sample_numbers = (10, 25, 30, 45)
people = [("An", 25), ("Bình", 19), ("Chi", 22), ("Dũng", 20)]

# xử lý (Processing)


def calculate_average(*args, **kwargs):
    if not args:
        return None
    precision = kwargs.get("precision", 2)
    return round(sum(args) / len(args), precision)


avg_with_numbers = calculate_average(*sample_numbers, precision=2)
avg_empty = calculate_average()
sorted_people = sorted(people, key=lambda person: person[1])

# xuất kết quả (Output)
print(f"Trung bình cộng của {sample_numbers}: {avg_with_numbers}")
if avg_empty is None:
    print("Trường hợp không truyền số nào: Không có dữ liệu để tính trung bình cộng.")
else:
    print(f"Trung bình cộng khi không truyền số: {avg_empty}")
print("Danh sách ban đầu:", people)
print("Danh sách sắp xếp theo tuổi tăng dần:", sorted_people)
