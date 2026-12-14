# Tiền xử lý (Pre-processing)
products = {
    "Bàn phím cơ": 1200000,
    "Chuột không dây": 650000,
    "Màn hình 27 inch": 5500000,
    "Tai nghe Bluetooth": 950000,
}

# xử lý (Processing)
original_products = products.copy()
for name, price in products.items():
    products[name] = round(price * 1.1, 2)

most_expensive_product = None
highest_price = None
for name in products:
    current_price = products.get(name)
    if current_price is not None and (highest_price is None or current_price > highest_price):
        highest_price = current_price
        most_expensive_product = name

# xuất kết quả (Output)
print("Giá sản phẩm ban đầu:", original_products)
print("Giá sản phẩm sau khi tăng 10%:")
for name, price in products.items():
    print(f"- {name}: {price:,.2f} VNĐ")

if most_expensive_product is not None:
    print(f"Sản phẩm có giá đắt nhất: {most_expensive_product} ({highest_price:,.2f} VNĐ)")
else:
    print("Danh sách sản phẩm đang trống.")
