import json
import os

class Person:
    def __init__(self, name, age, address):
        self.student_name = name
        self.age = age
        self.address = address

    def display_person_info(self):
        print(f"Name: {self.student_name}, Age: {self.age}, Address: {self.address}")

class Student(Person):
    def __init__(self, student_name, age, address, student_id):
        super().__init__(student_name, age, address)
        self.student_id = student_id
        self.courses = []
        self.grades = {}

    def add_grade(self, course_code, grade):
        self.grades[course_code] = grade

    def enroll_course(self, course_code):
        if course_code not in self.courses:
            self.courses.append(course_code)

    def display_student_info(self, courses_dict):
        print("Student Information:")
        print("Name:", self.student_name)
        print("ID:", self.student_id)
        print("Age:", self.age)
        print("Address:", self.address)
        enrolled_course_names = [courses_dict[code].course_name 
                             for code in self.courses if code in courses_dict]
        print("Enrolled Courses:", enrolled_course_names)
        print("Grades:", self.grades)

class Course:
    def __init__(self, name, code, instructor):
        self.course_name = name
        self.course_code = code
        self.instructor = instructor
        self.students = []  # store student IDs

    def add_student(self, student_id):
        if student_id not in self.students:
            self.students.append(student_id)

    def display_course_info(self, students_dict):
        print("Course Information:")
        print(f"Course Name: {self.course_name}")
        print(f"Code: {self.course_code}")
        print(f"Instructor: {self.instructor}")
        
        if not self.students:
            print("Enrolled Students: None")
        else:
            # Convert IDs to names using students dictionary
            student_names = [students_dict[sid].student_name 
                             for sid in self.students if sid in students_dict]
            print("Enrolled Students:", ", ".join(student_names))

def save_data(students, courses, filename="student_data.json"):
    data = {
        "students": {sid: vars(s) for sid, s in students.items()},
        "courses": {cid: vars(c) for cid, c in courses.items()}
    }
    with open(filename, "w") as f:
        json.dump(data, f)
    print("All student and course data saved successfully.")

def load_data(filename="student_data.json"):
    if not os.path.exists(filename):
        return {}, {}
    with open(filename, "r") as f:
        data = json.load(f)

    students = {}
    for sid, s in data["students"].items():
        stu = Student(s["student_name"], s["age"], s["address"], s["student_id"])
        stu.courses = s["courses"]
        stu.grades = s["grades"]
        students[sid] = stu

    courses = {}
    for cid, c in data["courses"].items():
        course = Course(c["course_name"], c["course_code"], c["instructor"])
        course.students = c["students"]
        courses[cid] = course

    print("Data loaded successfully.")
    return students, courses

def main():
    students, courses = load_data()

    while True:
        print("\n==== Student Management ====")
        print("1. Add New Student")
        print("2. Add New Course")
        print("3. Enroll Student in Course")
        print("4. Add Grade for Student")
        print("5. Display Student Details")
        print("6. Display Course Details")
        print("7. Save Data to File")
        print("8. Load Data from File")
        print("0. Exit")

        choice = input("Choose: ")

        if choice == "1":
            name = input("Name: ")
            age = int(input("Age: "))
            addr = input("Address: ")
            sid = input("Student ID: ")
            if sid in students:
                print("Student ID already exists.")
            else:
                students[sid] = Student(name, age, addr, sid)
                print(f"Student {name} (ID:{sid}) added successfully.")

        elif choice == "2":
            cname = input("Course name: ")
            code = input("Course code: ")
            inst = input("Instructor: ")
            if code in courses:
                print("Course code already exists.")
            else:
                courses[code] = Course(cname, code, inst)
                print(f"Course {cname} (Code:{code}) created with instructor {inst}.")

        elif choice == "3":
            sid = input("Student ID: ")
            code = input("Course code: ")
            if sid in students and code in courses:
                students[sid].enroll_course(code)
                courses[code].add_student(sid)
                print(f"Student {name} (ID:{sid}) enrolled in {cname} (Code:{code}).")
            else:
                print("Invalid Student ID or Course code.")

        elif choice == "4":
            sid = input("Student ID: ")
            code = input("Course code: ")
            if sid in students and code in students[sid].courses:
                grade = input("Grade: ")
                students[sid].add_grade(code, grade)
                print(f"Grade {grade} added for {students[sid].student_name} in {courses[code].course_name}.")
            else:
                print("Invalid Student ID or Student not enrolled in this course.")

        elif choice == "5":
            sid = input("Student ID: ")
            if sid in students:
                students[sid].display_student_info(courses)
            else:
                print(f"Student ID {sid} not found.")

        elif choice == "6":
            code = input("Course code: ")
            if code in courses:
                courses[code].display_course_info(students)
            else:
                print(f"Course Code {code} not found.")

        elif choice == "7":
            save_data(students, courses)
        
        elif choice == "8":
            students, courses = load_data("student_data.json")

        elif choice == "0":
            print("Exiting Student Management System. Goodbye!")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()


