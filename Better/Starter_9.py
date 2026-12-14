# Tiền xử lý (Pre-processing)
text = input("Nhập một chuỗi bất kỳ: ")

# xử lý (Processing)
cleaned_text = "".join(text.split())
char_count = len(cleaned_text)
normalized = cleaned_text.lower()
is_palindrome = char_count > 0 and normalized == normalized[::-1]

# xuất kết quả (Output)
print(f"Số lượng ký tự (không tính khoảng trắng): {char_count}")
if char_count == 0:
    print("Chuỗi không chứa ký tự nào để kiểm tra đối xứng.")
elif is_palindrome:
    print("Chuỗi trên LÀ chuỗi đối xứng (Palindrome).")
else:
    print("Chuỗi trên KHÔNG phải chuỗi đối xứng (Palindrome).")
