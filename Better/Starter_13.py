# Tiền xử lý (Pre-processing)
month = int(input("Nhập tháng (1-12): "))
year = int(input("Nhập năm (số nguyên dương): "))

# xử lý (Processing)
is_valid = 1 <= month <= 12 and year > 0
is_leap_year = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

if not is_valid:
    days = None
elif month in (1, 3, 5, 7, 8, 10, 12):
    days = 31
elif month in (4, 6, 9, 11):
    days = 30
else:
    days = 29 if is_leap_year else 28

# xuất kết quả (Output)
if not is_valid:
    print("Tháng hoặc năm không hợp lệ! Tháng phải từ 1 đến 12 và năm phải > 0.")
else:
    leap_text = "năm nhuận" if is_leap_year else "năm thường"
    print(f"Năm {year} là {leap_text}.")
    print(f"Tháng {month}/{year} có {days} ngày.")
