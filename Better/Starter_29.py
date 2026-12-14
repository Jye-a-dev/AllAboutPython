# Tiền xử lý (Pre-processing)
raw_a = input("Nhập số bị chia a: ")
raw_b = input("Nhập số chia b: ")

# xử lý (Processing)


def safe_divide(str_a, str_b):
    logs = []
    result = None
    try:
        num_a = float(str_a)
        num_b = float(str_b)
        quotient = num_a / num_b
    except ValueError:
        logs.append("Lỗi ValueError: Dữ liệu nhập vào không phải là số hợp lệ.")
    except ZeroDivisionError:
        logs.append("Lỗi ZeroDivisionError: Không thể thực hiện phép chia cho 0.")
    else:
        result = quotient
        logs.append("Phép chia thực hiện thành công.")
    finally:
        logs.append("Đã hoàn tất khối xử lý ngoại lệ (finally).")
    return result, logs


division_result, execution_logs = safe_divide(raw_a, raw_b)

# xuất kết quả (Output)
for log in execution_logs:
    print(log)
if division_result is not None:
    print(f"Kết quả phép chia {raw_a} / {raw_b} = {division_result:g}")
