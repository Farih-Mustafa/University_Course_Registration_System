from assign_grade import id_validation, grade_validation, course_code_validation

def reports():
    while True:
        student = id_validation(input("Enter student ID: ").strip()) 
        if not student:
            return
        
        print('''
========================================
             REPORTS
========================================

    1. Student Grade Report
    2. Student GPA Report
    3. Available Seats Report
    4. Course Enrollment Report
    5. Student Ranking
    6. Back to Main Menu

========================================
''')
        choice = input("Enter choice: ").strip()
        # 1. Student Grade Report
        if choice == '1':
            generate_grade_report(student)
        # 2. Student GPA Report
        elif choice == '2':
            generate_gpa_report(student)
        # 3. Available Seats Report
        elif choice == '3':
            pass
        # 4. Course Enrollment Report
        elif choice == '4':
            pass
        # 5. Student Ranking
        elif choice == '5':
            pass
        elif choice == '6':
            break

        else:
            print("Invalid choice")


def generate_grade_report(student):
    if student.grades:
        print(f"Student: {student.name}")
        for sub,grade in student.grades.items():
            print(f"{sub}: {grade}")
        return
    print("Student has no grades")

def generate_gpa_report():
    pass

def calculate_gpa():
    pass

def show_available_seats():
    pass


def generate_enrollment_report():
    pass

def generate_student_ranking():
    pass