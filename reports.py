# from students import Student

# validtion functions
def id_validation(student_id):
    student = Student.search_student(student_id)
    if not student:
            print("Student not found")
            return 
    return student
def course_code_validation(course_code, student):
    if course_code not in student.enrolled_courses:
            print("Student is not enrolled in this course.")
            return
    return course_code
def grade_validation(grade):
    try:
        grade = float(grade)
        if grade < 0 or grade > 100:
            print("invalid grade, must be between (0-100)")
            return
    except ValueError:
        print("invald grade")
        return
    return grade

def assign_grade():
    student = id_validation(input("Enter student ID: ").strip())
    if not student: 
        return
    
    course_code = course_code_validation((input("Enter course code: ").strip()), student)
    if not course_code:
        return
    
    grade = grade_validation(input("Enter Grade (0-100): ").strip())
    if grade is None:
        return

    # assign after validate 
    student.grades[course_code] = grade
    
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

        if choice == '1':
            generate_grade_report(student)

        elif choice == '2':
            generate_gpa_report(student)

        elif choice == '6':
            break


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