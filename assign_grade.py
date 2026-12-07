from people import search_student

# ---------- Validation functions ----------
def id_validation(student_id):
    student = search_student(student_id)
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
        if not 0 <= grade <= 100:
            print("invalid grade, must be between (0-100)")
            return
    except ValueError:
        print("invald grade")
        return
    return grade

# ----------  main function to assing a grade ----------
def assign_grade():
    student = id_validation(input("Enter student ID: ").strip())
    if not student: 
        return
    
    course_code = course_code_validation((input("Enter course code: ").strip().upper()), student)
    if not course_code:
        return
    
    grade = grade_validation(input("Enter Grade (0-100): ").strip())
    if grade is None:
        return

    # assign after validate 
    student.grades[course_code] = grade
    print(f"Grade {grade} saved for {student.name} in {course_code}.")
# ---------- tool to convert the score to points grade ----------
def convert_to_grade_points(grade):
    if grade >= 90:
        return 4.0
    elif grade >= 80:
        return 3.0
    elif grade >= 70:
        return 2.0
    elif grade >= 60:
        return 1.0 
    else:
        return 0.0
     
        
     