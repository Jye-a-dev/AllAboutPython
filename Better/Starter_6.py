# Tiền xử lý (Pre-processing)
chuoi = input("Nhập một chuỗi bất kỳ: ")

# xử lý (Processing)
ba_ký_tự_đầu = chuoi[:3]
ba_ký_tự_cuối = chuoi[-3:]
ký_tự_vị_trí_chẵn = chuoi[::2]
chuỗi_đảo_ngược = chuoi[::-1]

# xuất kết quả (Output)
print("3 ký tự đầu:", ba_ký_tự_đầu)
print("3 ký tự cuối:", ba_ký_tự_cuối)
print("Các ký tự ở vị trí chẵn:", ký_tự_vị_trí_chẵn)
print("Chuỗi đảo ngược:", chuỗi_đảo_ngược)