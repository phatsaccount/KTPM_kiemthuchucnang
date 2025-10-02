def student_discipline(GPA: float, violations: int, debt_terms: int) -> str:
    """
    Quản lý kỷ luật sinh viên dựa trên:
    - GPA: float, 0 <= GPA <= 4
    - violations: số lần vi phạm (int >=0)
    - debt_terms: số kỳ học phí nợ (int >=0)
    """
    if GPA < 0 or GPA > 4:
        return "Invalid"
    if violations < 0:
        return "Invalid"
    if debt_terms < 0:
        return "Invalid"

    if GPA < 1.0:
        return "Buộc thôi học"

    if debt_terms >= 2:
        return "Buộc thôi học"
    elif debt_terms == 1:
        return "Đình chỉ"

    if 1.0 <= GPA < 2.0:
        if violations >= 3:
            return "Đình chỉ"
        else:
            return "Cảnh cáo"

    if GPA >= 2.0:
        if violations == 0 and debt_terms == 0:
            return "Bình thường"
        elif 1 <= violations <= 2 and debt_terms == 0:
            return "Cảnh cáo"
        elif violations >= 3 or debt_terms >= 1:
            return "Đình chỉ"


#theo kiem thu bien 
test_cases = [
    ("B1", -0.1, 0, 0, "Invalid"),
    ("B2", 4.1, 0, 0, "Invalid"),
    ("B3", 1.5, -1, 0, "Invalid"),
    ("B4", 1.5, 2, -1, "Invalid"),
    ("B5", 0.5, 0, 0, "Buộc thôi học"),
    ("B6", 1.5, 2, 0, "Cảnh cáo"),
    ("B7", 1.5, 2, 1, "Đình chỉ"),
    ("B8", 1.5, 3, 0, "Đình chỉ"),
    ("B9", 2.5, 0, 0, "Bình thường"),
    ("B10", 2.5, 2, 0, "Cảnh cáo"),
    ("B11", 2.5, 3, 0, "Đình chỉ"),
    ("B12", 2.5, 1, 1, "Đình chỉ"),
    ("B13", 2.5, 0, 2, "Buộc thôi học"),
]

#Test Report
print("{:<5} {:<20} {:<20} {:<20} {:<10}".format("ID", "Input (GPA, vio, debt)", "Expected", "Actual", "Result"))
print("-"*80)
for tid, gpa, vio, debt, expected in test_cases:
    actual = student_discipline(gpa, vio, debt)
    result = "Passed" if actual == expected else "Failed"
    print("{:<5} {:<20} {:<20} {:<20} {:<10}".format(
        tid, f"({gpa}, {vio}, {debt})", expected, actual, result
    ))
    