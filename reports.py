from assign_grade import id_validation, convert_to_grade_points
from people import students, search_student

# validation functions
def is_my_student(student, instructor, catalog):
    return any(catalog.get_course(code).instructor_id == instructor.instructor_id for code in student.enrolled_courses)

def my_student_validation(student_id, instructor, catalog):
    student = id_validation(student_id)             
    if student is None:
        return None
    if not is_my_student(student, instructor, catalog):   
        print(f"{student.name} is not enrolled in any of your courses.")
        return None
    return student

def reports(catalog, instructor):
    while True:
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
            student = my_student_validation(input("Enter student ID: ").strip(), instructor, catalog)
            if student is not None:
                generate_grade_report(student)
        
        elif choice == '2':
            student = my_student_validation(input("Enter student ID: ").strip(), instructor, catalog)
            if student is not None:
                generate_gpa_report(student, catalog)

        elif choice == '3':
            show_available_seats(catalog)
        elif choice == '4':
            generate_enrollment_report(catalog, instructor.instructor_id)
        elif choice == '5':
            generate_student_ranking(catalog)
        elif choice == '6':
            break
        else:
            print("Invalid choice")


# ---------- 1. Grade report ----------
def generate_grade_report(student):
    if not student.grades:
        print("Student has no grades yet.")
        return
    print(f"\n===== GRADE REPORT: {student.name} ({student.student_id}) =====")
    for course_code, grade in student.grades.items():
        print(f"   {course_code}: {grade}")


# ---------- 2. GPA report ----------
def calculate_gpa(student, catalog):
    """returns (gpa, total_credits) - gpa is None if no grades"""
    total_credits = 0
    total_points = 0
    for course_code, grade in student.grades.items():
        credits = catalog.get_course(course_code).get_credit_hours()
        total_credits += credits
        total_points += convert_to_grade_points(grade) * credits
    if total_credits == 0:
        return None, 0
    return total_points / total_credits, total_credits

def generate_gpa_report(student, catalog):
    gpa, total_credits = calculate_gpa(student, catalog)
    if gpa is None:
        print("Student has no grades yet.")
        return
    print(f'''
======= STUDENT GPA REPORT =======

    Student: {student.name}
    ID: {student.student_id}

    Total Courses: {len(student.grades)}
    Total Credits: {total_credits:g}

    Cumulative GPA: {gpa:.2f} / 4.00

==================================''')


# ---------- 3. Available seats ----------
def show_available_seats(catalog):
    courses = sorted(catalog.courses.values(), key=lambda c: c.code)
    if not courses:
        print("No courses yet.")
        return
    print("\n========== AVAILABLE SEATS REPORT ==========")
    for course in courses:
        status = "FULL" if course.is_full() else f"{course.available_seats()} free"
        print(f"   {course.code} - {course.title}: {status} (of {course.capacity})")


# ---------- 4. Enrollment report ----------
def generate_enrollment_report(catalog, instructor_id=None):
    courses = sorted(catalog.courses.values(), key=lambda c: c.code)
    if instructor_id is not None:
        courses = [c for c in courses if c.instructor_id == instructor_id]
    if not courses:
        print("No courses to show.")
        return

    print("\n========== COURSE ENROLLMENT REPORT ==========")
    for course in courses:
        print(f"\n{course.code} - {course.title} "
              f"({len(course.enrolled_students)}/{course.capacity})")
        if not course.enrolled_students:
            print("   No students enrolled.")
        for student_id in course:                    
            student = search_student(student_id)
            name = student.name if student else "Unknown"
            print(f"   {student_id} - {name}")



# ---------- 5. Ranking ----------
def generate_student_ranking(catalog):
    ranking = []
    for student in students.values():
        gpa, _ = calculate_gpa(student, catalog)
        if gpa is not None:
            ranking.append((student, gpa))

    if not ranking:
        print("No students with grades yet.")
        return

    ranking.sort(key=lambda item: item[1], reverse=True)
    print("\n========== STUDENT RANKING ==========")
    for rank, (student, gpa) in enumerate(ranking, start=1):
        print(f"   {rank}. {student.name} ({student.student_id}) - GPA: {gpa:.2f}")