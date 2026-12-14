# Tiền xử lý (Pre-processing)
text = input("Nhập một đoạn văn bản: ")

# xử lý (Processing)
raw_words = text.lower().split()
counts = {}
punctuation = ".,!?;:\"'()[]{}"

for raw_word in raw_words:
    word = raw_word.strip(punctuation)
    if word:
        counts[word] = counts.get(word, 0) + 1

max_count = 0
most_frequent_words = []
for word, freq in counts.items():
    if freq > max_count:
        max_count = freq
        most_frequent_words = [word]
    elif freq == max_count:
        most_frequent_words.append(word)

# xuất kết quả (Output)
if not counts:
    print("Đoạn văn bản không có từ nào hợp lệ.")
else:
    print("Tần suất xuất hiện của từng từ:")
    for word, freq in counts.items():
        print(f"- '{word}': {freq} lần")
    print(f"Từ xuất hiện nhiều nhất ({max_count} lần): {', '.join(most_frequent_words)}")
