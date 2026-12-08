# =====================================================
#  sample_data.py
#  All sample data of the system (courses, instructors,
#  students, enrollments and grades).
#  main.py calls:  load_sample_data(catalog)
#
#  Test logins:
#    Students    : 1001 / 1111   1002 / 2222   1003 / 3333   1004 / 4444
#    Instructors : I101 / khaled123  (CS101, CS102, CS201, CS301)
#                  I102 / hoda123    (MATH101)
# =====================================================
from people import Student, Instructor, students, instructors


def load_sample_courses(catalog):
    # add_course(code, title, capacity, credit_hours, prerequisites, type)
    catalog.add_course("CS101", "Intro to Programming", 30, 3)
    catalog.add_course("MATH101", "Calculus I", 40, 3)
    catalog.add_course("CS102", "Programming Lab", 20, 4, ["CS101"], "lab")
    catalog.add_course("CS201", "Data Structures", 25, 3, ["CS101"])
    catalog.add_course("CS301", "Algorithms", 25, 4, ["CS201", "MATH101"])


def load_sample_instructors(catalog):
    # (id, name, college, email, department, courses they teach)
    sample = [
        ("I101", "Dr. Khaled Mostafa", "Engineering", "khaled@uni.edu", "Computer Science",
         "khaled123", ["CS101", "CS102", "CS201", "CS301"]),
        ("I102", "Dr. Hoda Samir", "Science", "hoda@uni.edu", "Mathematics",
         "hoda123", ["MATH101"]),
    ]
    for instructor_id, name, college, email, department, password, course_codes in sample:
        instructors[instructor_id] = Instructor(instructor_id, name, college, email,
                                                department, password)
        for code in course_codes:
            catalog.update_course(code, instructor_id=instructor_id)


def load_sample_students():
    sample = [
        ("1001", "Ahmed Ali",    "Engineering", "ahmed@uni.edu", "1111"),
        ("1002", "Sara Mohamed", "Science",     "sara@uni.edu",  "2222"),
        ("1003", "Omar Hassan",  "Engineering", "omar@uni.edu",  "3333"),
        ("1004", "Mona Adel",    "Arts",        "mona@uni.edu",  "4444"),   # no courses
    ]
    for student_id, name, college, email, password in sample:
        students[student_id] = Student(student_id, name, college, email, password)


def load_sample_enrollments(catalog):
    # student_id: {course_code: grade}   (None = enrolled, no grade yet)
    sample = {
        "1001": {"CS101": 95, "MATH101": 85, "CS201": None},   # GPA 3.50
        "1002": {"CS101": 72, "CS102": 65},                    # GPA 1.43
        "1003": {"MATH101": 60},                               # GPA 1.00
    }
    for student_id, courses in sample.items():
        student = students[student_id]
        for code, grade in courses.items():
            catalog.get_course(code).add_student(student_id)
            student.enrolled_courses.append(code)
            if grade is not None:
                student.grades[code] = grade


def load_sample_data(catalog):
    load_sample_courses(catalog)          # courses first (others need them)
    load_sample_instructors(catalog)
    load_sample_students()
    load_sample_enrollments(catalog)      # last (needs courses + students)
