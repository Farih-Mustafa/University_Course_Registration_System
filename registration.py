from people import search_student


class RegistrationSystem:

    def __init__(self, catalog):

        self.catalog = catalog

    # Find Student
    def find_student(self, student_id):

        student = search_student(student_id)

        if student is None:
            raise ValueError("Student not found.")

        return student

    # Find Course
    def find_course(self, course_code):

        return self.catalog.get_course(course_code)

    # Completed Courses
    def completed_courses(self, student):

        return [
            code for code, grade in student.grades.items()
            if grade >= 60
        ]

    # Enroll Student
    def enroll_student(self):

        student_id = input("Enter Student ID: ").strip()
        course_code = input("Enter Course Code: ").strip().upper()

        try:
            student = self.find_student(student_id)
            course = self.find_course(course_code)

            # Duplicate enrollment
            if course.code in student.enrolled_courses:
                raise ValueError("Duplicate enrollment.")

            # Full course
            if course.available_seats() <= 0:
                raise ValueError("Course is full.")

            # Check prerequisites
            self.catalog.check_prerequisites(
                course.code,
                self.completed_courses(student)
            )

            course.add_student(student.student_id)

            student.enrolled_courses.append(course.code)

            print("Student enrolled successfully.")

        except ValueError as e:
            print(e)

    # Drop Course
    def drop_course(self):

        student_id = input("Enter Student ID: ").strip()
        course_code = input("Enter Course Code: ").strip().upper()

        try:
            student = self.find_student(student_id)
            course = self.find_course(course_code)

            if course.code not in student.enrolled_courses:
                raise ValueError(
                    "Student is not enrolled in this course."
                )
            if course.code in student.grades:
                raise ValueError(
                    "Cannot drop a course that already has a grade.")
            
            student.enrolled_courses.remove(course.code)
            course.remove_student(student.student_id)

            print("Course dropped successfully.")

        except ValueError as e:
            print(e)

    # Show Schedule
    def show_schedule(self):

        student_id = input("Enter Student ID: ").strip()

        try:
            student = self.find_student(student_id)

            print("\n===== STUDENT SCHEDULE =====")

            if not student.enrolled_courses:
                print("No courses enrolled.")
                return

            for course_code in self.process_schedule(student):

                course = self.find_course(course_code)

                print(course.code, "-", course.title)

        except ValueError as e:
            print(e)

    # Check Enrollment
    def check_enrollment(self):

        student_id = input("Enter Student ID: ").strip()
        course_code = input("Enter Course Code: ").strip().upper()

        try:
            student = self.find_student(student_id)
            course = self.find_course(course_code)

            if course.code in student.enrolled_courses:
                print("Student is enrolled in this course.")

            else:
                print("Student is not enrolled in this course.")

        except ValueError as e:
            print(e)

    # Process Schedule using Iterator
    def process_schedule(self, student):

        return iter(student.enrolled_courses)