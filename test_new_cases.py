from btvn import student_discipline

def run_test_cases():
    """
    Kiểm thử chương trình student_discipline với các test cases mới
    """
    
    test_cases = [
        {"id": "TC01", "gpa": -1, "violations": 0, "debt_terms": 0},
        {"id": "TC02", "gpa": 0.5, "violations": 0, "debt_terms": 2},
        {"id": "TC03", "gpa": 1.5, "violations": 1, "debt_terms": 1},
        {"id": "TC04", "gpa": 2.5, "violations": 1, "debt_terms": 1},
        {"id": "TC05", "gpa": 3.0, "violations": -1, "debt_terms": 0},
        {"id": "TC06", "gpa": 1.5, "violations": 4, "debt_terms": 1},
        {"id": "TC07", "gpa": 2.5, "violations": 0, "debt_terms": 0},
        {"id": "TC08", "gpa": 2.5, "violations": 1, "debt_terms": 0},
        {"id": "TC09", "gpa": 1.9, "violations": 3, "debt_terms": 2},
        {"id": "TC10", "gpa": 3.0, "violations": 0, "debt_terms": -1}
    ]
    
    # Dự đoán kết quả
    expected_results = {
        "TC01": "Invalid",     
        "TC02": "Buộc thôi học", 
        "TC03": "Đình chỉ",    
        "TC04": "Đình chỉ",   
        "TC05": "Invalid",    
        "TC06": "Đình chỉ",    
        "TC07": "Bình thường",  
        "TC08": "Cảnh cáo",     
        "TC09": "Buộc thôi học",
        "TC10": "Invalid"      
    }
    
    print("=" * 90)
    print("KẾT QUẢ KIỂM THỬ CHƯƠNG TRÌNH STUDENT_DISCIPLINE")
    print("=" * 90)
    print(f"{'ID':<6} {'GPA':<6} {'Vi phạm':<8} {'Nợ kỳ':<8} {'Kết quả dự kiến':<15} {'Kết quả thực tế':<15} {'Trạng thái':<10}")
    print("-" * 90)
    
    passed = 0
    failed = 0
    
    for test_case in test_cases:
        test_id = test_case["id"]
        gpa = test_case["gpa"]
        violations = test_case["violations"]
        debt_terms = test_case["debt_terms"]
        

        actual_result = student_discipline(gpa, violations, debt_terms)
        expected_result = expected_results[test_id]
        
        status = "PASS" if actual_result == expected_result else "FAIL"
        if status == "PASS":
            passed += 1
        else:
            failed += 1
        
        print(f"{test_id:<6} {gpa:<6} {violations:<8} {debt_terms:<8} {expected_result:<15} {actual_result:<15} {status:<10}")
    
    print("-" * 90)
    print(f"TỔNG KẾT: {passed} PASS, {failed} FAIL")
    print(f"Tỷ lệ thành công: {passed/(passed+failed)*100:.1f}%")
    print("=" * 90)

def run_detailed_analysis():
    """
    Phân tích chi tiết từng test case
    """
    print("\nPHÂN TÍCH CHI TIẾT TỪNG TEST CASE:")
    # print("=" * 60)
    
    test_cases = [
        {"id": "TC01", "gpa": -1, "violations": 0, "debt_terms": 0},
        {"id": "TC02", "gpa": 0.5, "violations": 0, "debt_terms": 2},
        {"id": "TC03", "gpa": 1.5, "violations": 1, "debt_terms": 1},
        {"id": "TC04", "gpa": 2.5, "violations": 1, "debt_terms": 1},
        {"id": "TC05", "gpa": 3.0, "violations": -1, "debt_terms": 0},
        {"id": "TC06", "gpa": 1.5, "violations": 4, "debt_terms": 1},
        {"id": "TC07", "gpa": 2.5, "violations": 0, "debt_terms": 0},
        {"id": "TC08", "gpa": 2.5, "violations": 1, "debt_terms": 0},
        {"id": "TC09", "gpa": 1.9, "violations": 3, "debt_terms": 2},
        {"id": "TC10", "gpa": 3.0, "violations": 0, "debt_terms": -1}
    ]
    
    for test_case in test_cases:
        test_id = test_case["id"]
        gpa = test_case["gpa"]
        violations = test_case["violations"]
        debt_terms = test_case["debt_terms"]
        
        result = student_discipline(gpa, violations, debt_terms)
        
        print(f"\n{test_id}: GPA={gpa}, Vi phạm={violations}, Nợ kỳ={debt_terms}")
        print(f"Kết quả: {result}")
        
        # Giải thích logic
        if gpa < 0 or gpa > 4:
            print("→ Lý do: GPA không hợp lệ (phải từ 0-4)")
        elif violations < 0:
            print("→ Lý do: Số vi phạm không hợp lệ (phải >= 0)")
        elif debt_terms < 0:
            print("→ Lý do: Số kỳ nợ không hợp lệ (phải >= 0)")
        elif gpa < 1.0:
            print("→ Lý do: GPA < 1.0")
        elif debt_terms >= 2:
            print("→ Lý do: Nợ học phí >= 2 kỳ")
        elif debt_terms == 1:
            print("→ Lý do: Nợ học phí 1 kỳ")
        elif 1.0 <= gpa < 2.0:
            if violations >= 3:
                print("→ Lý do: GPA 1.0-2.0 và vi phạm >= 3")
            else:
                print("→ Lý do: GPA 1.0-2.0 và vi phạm < 3")
        elif gpa >= 2.0:
            if violations == 0 and debt_terms == 0:
                print("→ Lý do: GPA >= 2.0, không vi phạm, không nợ")
            elif 1 <= violations <= 2 and debt_terms == 0:
                print("→ Lý do: GPA >= 2.0, vi phạm 1-2 lần, không nợ")
            elif violations >= 3 or debt_terms >= 1:
                print("→ Lý do: GPA >= 2.0, vi phạm >= 3 hoặc nợ >= 1 kỳ")

if __name__ == "__main__":
    run_test_cases()
    # run_detailed_analysis()