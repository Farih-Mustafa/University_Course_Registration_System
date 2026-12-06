from University_Course_Registration_System.reports import reports,assign_grade

def main():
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
        if choice == '1':
            pass
        elif choice == '2':
            pass
        elif choice == '3':
            pass
        elif choice == '4':
            pass 
        elif choice == '5':
            pass
        elif choice == '6':
            assign_grade()
        elif choice == '7':
            reports()
        elif choice == '8':
            break
        else:
            print(f"invalid input")

if __name__ == "__main__":
    main()
