from assign_grade import id_validation, grade_validation, course_code_validation, convert_to_letter_grade
from courses import Course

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
        for course,grade in student.grades.items():
            print(f"{course}: {grade}")
        return
    print("Student has no grades")

def generate_gpa_report(student):
    student_id = student.id
    student_name = student.name
    grades = student.grades
    if not grades:
        print("Student has no grades yet")
        return

    total_courses = len(grades)
    total_credits = sum()
    gpa = calculate_gpa(grades)
    


    

def calculate_gpa(grades):
    gpa = 0.0
    for course,grade in grades.items():
        grade_point = convert_to_letter_grade(grade)
        course_hours = Course.hours
        gpa = (grade_point * course_hours)/course_hours
    return 0.0
    

def show_available_seats():
    pass


def generate_enrollment_report():
    pass

def generate_student_ranking():
    pass