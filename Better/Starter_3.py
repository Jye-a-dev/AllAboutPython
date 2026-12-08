# Tiền xử lý (Pre-processing)
total_int_seconds = int(input("Nhập tổng số giây: "))
# xử lý (Processing)
hours = total_int_seconds // 3600
minutes = (total_int_seconds % 3600) // 60
seconds = total_int_seconds % 60
time_format = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
# xuất kết quả (Output)
print(f"Từ số giây trên {total_int_seconds} đổi qua dạng HH:MM:SS là: {time_format}")

