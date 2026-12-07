import re

class Person:
    def __init__(self, person_id, name, college, email):
        self.person_id = person_id
        self.name = name
        self.college = college
        self.email = email

    def display_profile(self):
        print("ID:", self.person_id)
        print("Name:", self.name)
        print("College:", self.college)
        print("Email:", self.email)

# Student Class
class Student(Person):
    def __init__(self, student_id, name, college, email):
        super().__init__(student_id, name, college, email)
        self.student_id = student_id
        self.enrolled_courses = []
        self.grades = {}

    def display_profile(self):
        super().display_profile()
        print("Enrolled Courses:", self.enrolled_courses)

# Instructor Class
class Instructor(Person):
    def __init__(self, instructor_id, name, college, email, department):
        super().__init__(instructor_id, name, college, email)
        self.department = department

    def display_profile(self):
        super().display_profile()
        print("Department:", self.department)


# Dictionaries
students = {}
instructors = {}

# Register Student
def register_student():

    while True:
        student_id = input("Enter Student ID: ").strip()
        result = re.fullmatch(r"[0-9]{4}", student_id)
        if result is None:
            print("Invalid Student ID. Enter 4 digits.")
            continue
        if student_id in students:
            print("Student already exists.")
            continue
        break
    while True:
        name = input("Enter Name: ").strip()

        if name.strip() == "":
            print("Name cannot be empty.")
            continue

        break

    while True:
        college = input("Enter College: ").strip()

        if college.strip() == "":
            print("College cannot be empty.")
            continue

        break

    while True:
        email = input("Enter Email: ").strip()
        result = re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email)
        if result is None:
            print("Invalid Email.")
            continue

        break

    student = Student(student_id, name, college, email)
    students[student_id] = student
    print("Student registered successfully.")
    return student

# Add Instructor
def add_instructor():

    while True:
        instructor_id = input("Enter Instructor ID: ").strip()
        result = re.fullmatch(r"I[0-9]{3}", instructor_id)

        if result is None:
            print("Invalid Instructor ID. Example: I101")
            continue

        if instructor_id in instructors:
            print("Instructor already exists.")
            continue

        break

    while True:
        name = input("Enter Name: ").strip()

        if name.strip() == "":
            print("Name cannot be empty.")
            continue

        break

    while True:
        college = input("Enter College: ").strip()

        if college.strip() == "":
            print("College cannot be empty.")
            continue

        break


    while True:
        email = input("Enter Email: ").strip()

        result = re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email)

        if result is None:
            print("Invalid Email.")
            continue

        break

    department = input("Enter Department: ").strip()

    instructor = Instructor(
        instructor_id, name, college, email, department
    )

    instructors[instructor_id] = instructor

    print("Instructor added successfully.")
    return instructor

# Search Student
def search_student(student_id):
    return students.get(student_id)

# Search Instructor
def search_instructor(instructor_id):
    return instructors.get(instructor_id)

# Display Profiles
def display_profiles():

    print("All Students:")

    for student in students.values():
        student.display_profile()
        print("----------------")

    print("All Instructors:")

    for instructor in instructors.values():
        instructor.display_profile()
        print("----------------")