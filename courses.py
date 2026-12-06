import re

COURSE_CODE_PATTERN = r"[A-Z]{2,4}\d{3}"


def validate_course_code(code):
    code = str(code).strip().upper()
    if not re.fullmatch(COURSE_CODE_PATTERN, code):
        raise ValueError(f"Invalid course code '{code}'. Example: CS101")
    return code


def validate_credit_hours(hours):
    # works with a number (3 or 1.5) or text from input() ("3" or "1.5")
    try:
        hours = float(hours)                    
    except ValueError:
        raise ValueError("Credit hours must be a number.")
    if not hours >= 1:                          
        raise ValueError("Credit hours cannot be less than 1.")
    return hours


#  Course base class
class Course:
    def __init__(self, code, title, capacity, credit_hours, prerequisites=None):
        self.code = validate_course_code(code)
        self.title = title
        self.capacity = capacity
        self.credit_hours = validate_credit_hours(credit_hours)
        self.prerequisites = prerequisites or []   # list of course codes
        self.instructor_id = None                  # set later (see people.py)
        self.enrolled_students = []                # list of student IDs

    def available_seats(self):
        return self.capacity - len(self.enrolled_students)

    def is_full(self):
        return self.available_seats() <= 0

    def add_student(self, student_id):
        if student_id in self.enrolled_students:
            raise ValueError(f"{student_id} is already enrolled in {self.code}.")
        if self.is_full():
            raise ValueError(f"{self.code} is full.")
        self.enrolled_students.append(student_id)

    def remove_student(self, student_id):
        if student_id not in self.enrolled_students:
            raise ValueError(f"{student_id} is not enrolled in {self.code}.")
        self.enrolled_students.remove(student_id)

    def __iter__(self):
        # Iterator: lets us write  for student_id in course:
        return iter(self.enrolled_students)

    def get_credit_hours(self):
        return self.credit_hours

    # ---- method that the subclasses OVERRIDE (polymorphism) ----
    def get_details(self):
        prereq = ", ".join(self.prerequisites) or "None"
        return (f"{self.code} - {self.title}\n"
                f"  Credit hours: {self.credit_hours}\n"
                f"  Prerequisites: {prereq}\n"
                f"  Seats: {self.available_seats()} free of {self.capacity}")


# Subclasses

class LectureCourse(Course):
    def __init__(self, code, title, capacity, credit_hours,
                 prerequisites=None, room="TBA"):
        super().__init__(code, title, capacity, credit_hours, prerequisites)
        self.room = room

    def get_details(self):
        return (super().get_details() +
                f"\n  Type: Lecture,  Room: {self.room}")


class LabCourse(Course):
    def __init__(self, code, title, capacity, credit_hours,
                 prerequisites=None, lab_fee=50):
        super().__init__(code, title, capacity, credit_hours, prerequisites)
        self.lab_fee = lab_fee

    def get_details(self):
        return (super().get_details() +
                f"\n  Type: Lab,  Lab fee: ${self.lab_fee}")


#  CourseCatalog: owns the dictionary {code: Course}

class CourseCatalog:
    def __init__(self):
        self.courses = {}

    def get_course(self, code):
        code = validate_course_code(code)
        if code not in self.courses:
            raise ValueError(f"Course {code} does not exist.")
        return self.courses[code]

    def add_course(self, code, title, capacity, credit_hours,
                   prerequisites=None, course_type="lecture"):
        code = validate_course_code(code)
        if code in self.courses:
            raise ValueError(f"Course {code} already exists.")
        if capacity <= 0:
            raise ValueError("Capacity must be more than 0.")
        credit_hours = validate_credit_hours(credit_hours)

        prerequisites = [validate_course_code(p) for p in (prerequisites or [])]
        for p in prerequisites:
            if p not in self.courses:
                raise ValueError(f"Prerequisite {p} does not exist.")

        if course_type == "lab":
            course = LabCourse(code, title, capacity, credit_hours, prerequisites)
        else:
            course = LectureCourse(code, title, capacity, credit_hours, prerequisites)

        self.courses[code] = course
        return course

    def update_course(self, code, title=None, capacity=None, instructor_id=None,
                      credit_hours=None):
        course = self.get_course(code)
        if title:
            course.title = title
        if capacity is not None:
            if capacity < len(course.enrolled_students):
                raise ValueError("Capacity is less than the students already enrolled.")
            course.capacity = capacity
        if instructor_id:
            course.instructor_id = instructor_id
        if credit_hours is not None:
            course.credit_hours = validate_credit_hours(credit_hours)
        return course

    # ---- delete ----
    def remove_course(self, code):
        course = self.get_course(code)
        if course.enrolled_students:
            raise ValueError("Cannot delete a course that has students.")
        del self.courses[course.code]

    def get_course_details(self, code):
        return self.get_course(code).get_details()   # polymorphic call

    def get_missing_prerequisites(self, code, completed_courses):
        missing = []
        for prereq in self.get_course(code).prerequisites:
            if prereq not in completed_courses:
                missing.append(prereq)
                missing += self.get_missing_prerequisites(prereq, completed_courses)
        return missing

    def check_prerequisites(self, code, completed_courses):
        """True if allowed, otherwise raises ValueError."""
        missing = self.get_missing_prerequisites(code, completed_courses)
        if missing:
            raise ValueError(f"Cannot take {code}. Missing: {', '.join(missing)}")
        return True

    def get_available_courses(self, completed_courses=None):
        completed = completed_courses or []
        available = filter(
            lambda c: not c.is_full()
            and c.code not in completed
            and not self.get_missing_prerequisites(c.code, completed),
            self.courses.values(),
        )
        return sorted(available, key=lambda c: c.code)


#  Sample data call this from main.py to start with 5 courses
#  add_course(code, title, capacity, credit_hours, prerequisites, type)

def load_sample_courses(catalog):
    catalog.add_course("CS101", "Intro to Programming", 30, 3)
    catalog.add_course("MATH101", "Calculus I", 40, 3)
    catalog.add_course("CS102", "Programming Lab", 20, 4, ["CS101"], "lab")
    catalog.add_course("CS201", "Data Structures", 25, 3, ["CS101"])
    catalog.add_course("CS301", "Algorithms", 25, 4, ["CS201", "MATH101"])


# User input functions: they re-ask when the input is wrong
#    main.py just calls them, ex add_course_menu(catalog)

def ask_valid(prompt, check):
    while True:
        try:
            return check(input(prompt))
        except ValueError as error:
            print("Error:", error, "- please try again.\n")


def positive_number(text):
    try:
        number = int(text)
    except ValueError:
        raise ValueError("Please enter a whole number.")
    if number <= 0:
        raise ValueError("The number must be bigger than 0.")
    return number


def non_empty(text):
    if not text.strip():
        raise ValueError("This cannot be empty.")
    return text.strip()


def lecture_or_lab(text):
    text = text.strip().lower()
    if text not in ("lecture", "lab"):
        raise ValueError("Type must be 'lecture' or 'lab'.")
    return text


def add_course_menu(catalog):
    def new_code(text):
        code = validate_course_code(text)
        if code in catalog.courses:
            raise ValueError(f"Course {code} already exists.")
        return code

    def prerequisite_list(text):
        codes = [validate_course_code(p) for p in text.split(",") if p.strip()]
        for code in codes:
            if code not in catalog.courses:
                raise ValueError(f"Prerequisite {code} does not exist.")
        return codes

    code = ask_valid("Course code (e.g. CS101): ", new_code)
    title = ask_valid("Course title: ", non_empty)
    capacity = ask_valid("Capacity: ", positive_number)
    credit_hours = ask_valid("Credit hours: ", validate_credit_hours)
    prereqs = ask_valid("Prerequisites (comma separated, Enter for none): ",
                        prerequisite_list)
    course_type = ask_valid("Type (lecture/lab): ", lecture_or_lab)

    catalog.add_course(code, title, capacity, credit_hours, prereqs, course_type)
    print(f"Course {code} added successfully.")


def update_course_menu(catalog):
    course = ask_valid("Course code to update: ", catalog.get_course)  # re-asks if not found

    def optional_capacity(text):
        if not text.strip():
            return None                      # Enter = keep the old value
        number = positive_number(text)
        if number < len(course.enrolled_students):
            raise ValueError(f"{len(course.enrolled_students)} students are already enrolled.")
        return number

    def optional_credit_hours(text):
        if not text.strip():
            return None                      # Enter = keep the old value
        return validate_credit_hours(text)

    title = input("New title (Enter to keep): ").strip() or None
    capacity = ask_valid("New capacity (Enter to keep): ", optional_capacity)
    credit_hours = ask_valid("New credit hours (Enter to keep): ", optional_credit_hours)

    catalog.update_course(course.code, title, capacity, credit_hours=credit_hours)
    print(f"Course {course.code} updated.")


def delete_course_menu(catalog):
    course = ask_valid("Course code to delete: ", catalog.get_course)
    try:
        catalog.remove_course(course.code)
        print(f"Course {course.code} deleted.")
    except ValueError as error:               # e.g. the course still has students
        print("Error:", error)


def show_course_menu(catalog):
    course = ask_valid("Course code: ", catalog.get_course)
    print(course.get_details())


#  test

if __name__ == "__main__":
    catalog = CourseCatalog()
    load_sample_courses(catalog)

    print(" Course details (polymorphism) ")
    print(catalog.get_course_details("CS101"))
    print(catalog.get_course_details("CS102"))

    print("\n missing prerequisites for CS301 ")
    print("Nothing completed :", catalog.get_missing_prerequisites("CS301", []))
    print("CS101 completed   :", catalog.get_missing_prerequisites("CS301", ["CS101"]))

    print("\n available for a student who finished CS101 ")
    for c in catalog.get_available_courses(["CS101"]):
        print(" ", c.code, "-", c.title)

    print("\n Exceptions (try / except) ")
    tests = [
        lambda: catalog.add_course("C1", "Bad code", 10, 3),            # regex
        lambda: catalog.add_course("CS101", "Duplicate", 10, 3),        # duplicate
        lambda: catalog.add_course("CS150", "Bad hours", 10, 0),        # credit hours too low
        lambda: catalog.add_course("CS151", "Bad hours", 10, "abc"),    # credit hours not a number
        lambda: catalog.check_prerequisites("CS301", ["CS101"]),        # prerequisite
        lambda: catalog.get_course("HIST999"),                          # not found
    ]
    for test in tests:
        try:
            test()
        except ValueError as error:
            print("Error:", error)

    course = catalog.update_course("CS201", capacity=1)
    course.add_student("S1")
    try:
        course.add_student("S2")                                        # full course
    except ValueError as error:
        print("Error:", error)