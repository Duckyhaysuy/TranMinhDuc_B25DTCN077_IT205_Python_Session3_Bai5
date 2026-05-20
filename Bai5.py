while True:
    print("\n==========================================================")
    print("    KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI")
    print("==========================================================\n")
    print("[Nhập thông tin nhân viên]")

    while True:
        employee_id = input("1. Enter Employee ID: ").strip()
        if employee_id:
            break
        print("[!] LỖI: Mã nhân viên không được để trống. Vui lòng nhập lại!")

    while True:
        employee_name = input("2. Enter Full Name: ").strip()
        if employee_name:
            break
        print("[!] LỖI: Tên nhân viên không được để trống. Vui lòng nhập lại!")

    while True:
        salary_input = input("3. Enter current Salary in VND (Number > 0): ").strip()
        if salary_input.isdigit() and int(salary_input) > 0:
            current_salary = float(salary_input)
            break
        print("[!] LỖI: Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!")

    while True:
        score_input = input("4. Enter Performance Score (1.0 to 5.0): ").strip()
        parts = score_input.split(".")
        is_valid = False
        if len(parts) == 1 and parts[0].isdigit():
            is_valid = True
        elif len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
            is_valid = True
        
        if is_valid:
            performance_score = float(score_input)
            if 1.0 <= performance_score <= 5.0:
                break
        print("[!] LỖI: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0!")

    while True:
        exp_input = input("5. Enter Year of Experience (Integer >= 0): ").strip()
        if exp_input.isdigit():
            experience_years = int(exp_input)
            break
        print("[!] LỖI: Số năm kinh nghiệm không được nhỏ hơn 0. Vui lòng nhập lại!")

    print("\n==========================================================")
    print("                      E-PROFILE CẬP NHẬT")
    print("==========================================================\n")
    print(f"- ID: {employee_id}")
    print(f"- Name: {employee_name}")
    print(f"- Salary: {current_salary:.0f} VND")
    print(f"- KPI Score: {performance_score} / 5.0")
    print(f"- Experience: {experience_years} years")

    print("\n==========================================================")
    print("                         IT SYSTEM LOG")
    print("==========================================================")
    print(f"{'employee_id':<20} | {str(type(employee_id))}")
    print(f"{'employee_name':<20} | {str(type(employee_name))}")
    print(f"{'current_salary':<20} | {str(type(current_salary))}")
    print(f"{'performance_score':<20} | {str(type(performance_score))}")
    print(f"{'experience_years':<20} | {str(type(experience_years))}")
    print("==========================================================\n")

    choice = input("Do you want to enter another employee? (y/n): ").strip().lower()
    if choice == 'n':
        print("\nĐang tắt Kiosk... Tạm biệt!")
        break