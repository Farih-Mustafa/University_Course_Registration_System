from gettext import Catalog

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
def course_owner_validation(course_code, instructor, catalog):
    try:
        course = catalog.get_course(course_code)    
    except ValueError as error:                      
        print(error)
        return None
    if course.instructor_id != instructor.instructor_id:
        print("You can only grade your own courses.")
        return None
    return course.code


# ----------  main function to assing a grade ----------
def assign_grade(instructor, catalog):
    student = id_validation(input("Enter student ID: ").strip())
    if not student:
        return
    course_code = course_owner_validation(input("Enter course code: ").strip().upper(), student, catalog)
    if course_code is None:
        return
    if course_code_validation(course_code, instructor) is None:
        return
    grade = grade_validation(input("Enter Grade (0-100): ").strip())
    if grade is None:
        return

    # assign after validate
    student.grades[course_code] = grade
    print(f"Grade {grade} saved for {student.name} in {course_code}.")

# ---------- Grade policy ----------
def make_grade_policy(pass_mark=60):                              
    scale = [(90, 4.0), (80, 3.0), (70, 2.0), (pass_mark, 1.0)]  

    def to_points(grade):                                        
        for minimum, points in scale:                            
            if grade >= minimum:
                return points
        return 0.0

    return to_points                                              

convert_to_grade_points = make_grade_policy()                            
     