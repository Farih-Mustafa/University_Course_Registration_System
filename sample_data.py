import json
import os
from people import Student, Instructor, students, instructors
from courses import LabCourse

DATA_FILE = "sample_data.json"
_catalog_ref = None


def load_sample_data(catalog):
    global _catalog_ref
    _catalog_ref = catalog

    if not os.path.exists(DATA_FILE):
        return

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    for c in data.get("courses", []):
        catalog.add_course(
            c["code"],
            c["title"],
            c["capacity"],
            c["credit_hours"],
            c.get("prerequisites", []),
            c.get("type", "lecture"),
            c.get("instructor_id")
        )

    for inst in data.get("instructors", []):
        instructors[inst["id"]] = Instructor(
            inst["id"],
            inst["name"],
            inst["college"],
            inst["email"],
            inst["department"],
            inst["password"]
        )

    for st in data.get("students", []):
        students[st["id"]] = Student(
            st["id"],
            st["name"],
            st["college"],
            st["email"],
            st["password"]
        )

    for student_id, courses in data.get("enrollments", {}).items():
        if student_id in students:
            student = students[student_id]
            for code, grade in courses.items():
                catalog.get_course(code).add_student(student_id)
                student.enrolled_courses.append(code)
                if grade is not None:
                    student.grades[code] = grade


def save_data(catalog=None):
    cat = catalog or _catalog_ref
    if cat is None:
        return

    courses_list = []
    for c in cat.courses.values():
        c_type = "lab" if isinstance(c, LabCourse) else "lecture"
        courses_list.append({
            "code": c.code,
            "title": c.title,
            "capacity": c.capacity,
            "credit_hours": c.credit_hours,
            "prerequisites": c.prerequisites,
            "type": c_type,
            "instructor_id": c.instructor_id
        })

    instructors_list = [
        {
            "id": inst.instructor_id,
            "name": inst.name,
            "college": inst.college,
            "email": inst.email,
            "department": inst.department,
            "password": inst.password
        }
        for inst in instructors.values()
    ]

    students_list = [
        {
            "id": st.student_id,
            "name": st.name,
            "college": st.college,
            "email": st.email,
            "password": st.password
        }
        for st in students.values()
    ]

    enrollments_dict = {}
    for st in students.values():
        if st.enrolled_courses:
            enrollments_dict[st.student_id] = {
                code: st.grades.get(code, None)
                for code in st.enrolled_courses
            }

    data = {
        "courses": courses_list,
        "instructors": instructors_list,
        "students": students_list,
        "enrollments": enrollments_dict
    }

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
