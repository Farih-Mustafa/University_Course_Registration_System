from people import login_student, login_instructor, register_student, add_instructor, display_profiles
from courses import CourseCatalog, add_course_menu, update_course_menu, delete_course_menu, show_course_menu
from registration import RegistrationSystem
from assign_grade import assign_grade
from reports import reports, generate_grade_report, generate_gpa_report, generate_enrollment_report
from sample_data import load_sample_data


def student_dashboard(student, catalog, system):
    while True:
        print(f'''
========================================
    STUDENT DASHBOARD - {student.name}
========================================
    1. My Profile
    2. My Schedule
    3. Available Courses
    4. Course Details
    5. Enroll in Course
    6. Drop Course
    7. My Grades
    8. My GPA
    9. Logout
========================================''')
        choice = input("Enter your choice: ").strip()

        try:
            if choice == '1':
                student.display_profile()
            elif choice == '2':
                system.show_schedule(student)
            elif choice == '3':
                completed = system.completed_courses(student)
                for course in catalog.get_available_courses(completed):
                    print(f"   {course.code} - {course.title} ({course.available_seats()} seats)")
            elif choice == '4':
                show_course_menu(catalog)
            elif choice == '5':
                system.enroll_student(student)
            elif choice == '6':
                system.drop_course(student)
            elif choice == '7':
                generate_grade_report(student)
            elif choice == '8':
                generate_gpa_report(student, catalog)
            elif choice == '9':
                print("Logged out.")
                break
            else:
                print("Invalid choice, please enter a number from 1 to 9.")
        except ValueError as error:
            print("Error:", error)



def instructor_dashboard(instructor, catalog):
    while True:
        print(f'''
========================================
    INSTRUCTOR DASHBOARD - {instructor.name}
========================================
    1. Register Student
    2. Add Instructor
    3. View All Users
    4. Add Course
    5. Update Course
    6. Delete Course
    7. My Students
    8. Assign / Update Grade
    9. Reports
    10. Logout
========================================''')
        choice = input("Enter your choice: ").strip()

        try:
            if choice == '1':
                register_student()
            elif choice == '2':
                add_instructor()
            elif choice == '3':
                display_profiles()
            elif choice == '4':
                add_course_menu(catalog, instructor)
            elif choice == '5':
                update_course_menu(catalog, instructor)
            elif choice == '6':
                delete_course_menu(catalog, instructor)
            elif choice == '7':
                generate_enrollment_report(catalog, instructor.instructor_id)
            elif choice == '8':
                assign_grade(instructor, catalog)
            elif choice == '9':
                reports(catalog, instructor)
            elif choice == '10':
                print("Logged out.")
                break
            else:
                print("Invalid choice, please enter a number from 1 to 10.")
        except ValueError as error:
            print("Error:", error)



def main():
    catalog = CourseCatalog()
    load_sample_data(catalog)
    system = RegistrationSystem(catalog)

    while True:
        print('''
========================================
    UNIVERSITY COURSE REGISTRATION
========================================
    1. Student Login
    2. Instructor Login
    3. Exit
========================================''')
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            student = login_student()               
            if student is not None:
                student_dashboard(student, catalog, system)
        elif choice == '2':
            instructor = login_instructor()        
            if instructor is not None:
                instructor_dashboard(instructor, catalog)
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please enter a number from 1 to 3.")


if __name__ == "__main__":
    main()