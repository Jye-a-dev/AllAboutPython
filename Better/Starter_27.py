# Tiền xử lý (Pre-processing)
kwh = float(input("Nhập số kWh điện tiêu thụ: "))
custom_price = float(input("Nhập đơn giá tùy chỉnh (VNĐ/kWh): "))

# xử lý (Processing)


def tinh_tien_dien(so_kwh, don_gia=2500):
    if so_kwh < 0 or don_gia < 0:
        return None
    return so_kwh * don_gia


default_bill = tinh_tien_dien(kwh)
custom_bill = tinh_tien_dien(kwh, custom_price)

# xuất kết quả (Output)
if default_bill is None or custom_bill is None:
    print("Số kWh và đơn giá phải là giá trị không âm (>= 0).")
else:
    print(f"Tiền điện với đơn giá mặc định (2,500 VNĐ/kWh): {default_bill:,.2f} VNĐ")
    print(f"Tiền điện với đơn giá tùy chỉnh ({custom_price:,.2f} VNĐ/kWh): {custom_bill:,.2f} VNĐ")
