import re


class Person:
    def __init__(self, person_id, name, college, email, password):
        self.person_id = person_id
        self.name = name
        self.college = college
        self.email = email
        self.password = password

    def display_profile(self):
        print("ID:", self.person_id)
        print("Name:", self.name)
        print("College:", self.college)
        print("Email:", self.email)


# Student Class
class Student(Person):
    def __init__(self, student_id, name, college, email, password):
        super().__init__(student_id, name, college, email, password)
        self.student_id = student_id
        self.enrolled_courses = []
        self.grades = {}

    def display_profile(self):
        super().display_profile()
        print("Enrolled Courses:", self.enrolled_courses)


# Instructor Class
class Instructor(Person):
    def __init__(self, instructor_id, name, college, email, department, password):
        super().__init__(instructor_id, name, college, email, password)
        self.department = department
        self.instructor_id = instructor_id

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
        email = input("Enter Email: ")
        result = re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email)
        if result is None:
            print("Invalid Email.")
            continue
        break

    while True:
        password = input("Create Password: ").strip()
        if password != "":
            break
        print("Password cannot be empty.")

    student = Student(student_id, name, college, email, password)
    students[student_id] = student
    from sample_data import save_data
    save_data()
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
        college = input("Enter College: ")
        if college.strip() == "":
            print("College cannot be empty.")
            continue
        break

    while True:
        email = input("Enter Email: ")
        result = re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email)
        if result is None:
            print("Invalid Email.")
            continue
        break

    while True:
        department = input("Enter Department: ")
        if department.strip() == "":
            print("Department cannot be empty.")
            continue
        break

    while True:
        password = input("Create Password: ").strip()
        if password != "":
            break
        print("Password cannot be empty.")

    instructor = Instructor(
        instructor_id, name, college, email, department, password
    )

    instructors[instructor_id] = instructor
    from sample_data import save_data
    save_data()

    print("Instructor added successfully.")
    return instructor


# login student
def login_student():
    student_id = input("Enter Student ID: ").strip()

    student = students.get(student_id)

    if student is None:
        print("Student not found.")
        return None

    for attempt in range(3):
        password = input("Enter Password: ")

        if student.password == password:
            print("Student login successful.")
            return student

        else:
            print("Wrong Password.")
            print("Attempts remaining:", 2 - attempt)

    print("Login failed. You have used all 3 attempts.")
    return None


# login instructor
def login_instructor():
    instructor_id = input("Enter Instructor ID: ").strip()

    instructor = instructors.get(instructor_id)

    if instructor is None:
        print("Instructor not found.")
        return None

    for attempt in range(3):
        password = input("Enter Password: ")

        if instructor.password == password:
            print("Instructor login successful.")
            return instructor

        else:
            print("Wrong Password.")
            print("Attempts remaining:", 2 - attempt)

    print("Login failed. You have used all 3 attempts.")
    return None


# Search Student
def search_student(student_id):
    student = students.get(student_id)

    if student is None:
        return None

    return student


# Search Instructor
def search_instructor(instructor_id):
    instructor = instructors.get(instructor_id)

    if instructor is None:
        return None

    return instructor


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