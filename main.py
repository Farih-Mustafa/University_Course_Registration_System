from people import register_student
from courses import CourseCatalog, load_sample_courses, add_course_menu
from registration import RegistrationSystem
from assign_grade import assign_grade
from reports import reports


def main():
    catalog = CourseCatalog()          # الكتالوج الوحيد في البرنامج
    load_sample_courses(catalog)
    system = RegistrationSystem(catalog)

    while True:
        print('''
========================================
    UNIVERSITY COURSE REGISTRATION
========================================
    1. Register Student
    2. Add Course
    3. Enroll Student in Course
    4. Drop Course
    5. Show Student Schedule
    6. Assign / Update Grade
    7. Reports
    8. Quit
========================================
    ''')
        choice = input("Enter your choice: ").strip()
        try:
            if choice == '1':
                register_student()
            elif choice == '2':
                add_course_menu(catalog)
            elif choice == '3':
                system.enroll_student()
            elif choice == '4':
                system.drop_course() 
            elif choice == '5':
                system.show_schedule()
            elif choice == '6':
                assign_grade()
            elif choice == '7':
                reports(catalog)
            elif choice == '8':
                break
            else:
                print("Invalid choice, please enter a number from 1 to 8.")
        except ValueError as error:
            print("Error:", error)

if __name__ == "__main__":
    main()
