# Tiền xử lý (Pre-processing)
courses = [
    ("Toán cao cấp", 3, 8.5),
    ("Lập trình Python", 4, 9.0),
    ("Cấu trúc dữ liệu", 3, 7.5),
    ("Cơ sở dữ liệu", 3, 8.0),
]

# xử lý (Processing)
total_credits = 0
total_weighted_score = 0.0
course_summaries = []

for course_name, credits, score in courses:
    if credits <= 0:
        continue
    total_credits += credits
    total_weighted_score += credits * score
    course_summaries.append(f"- {course_name}: {credits} tín chỉ, điểm {score}")

weighted_gpa = total_weighted_score / total_credits if total_credits > 0 else 0.0

# xuất kết quả (Output)
print("Danh sách môn học:")
print("\n".join(course_summaries) if course_summaries else "Không có môn học hợp lệ.")
print(f"Tổng số tín chỉ: {total_credits}")
print(f"Điểm trung bình tích lũy theo trọng số tín chỉ: {weighted_gpa:.2f}")
