import json
import os

FILE_NAME = "student management"


class StudentManagementSystem:
    def __init__(self):
        self.students = self.load_students()

    def load_students(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        return []

    def save_students(self):
        with open(FILE_NAME, "w") as file:
            json.dump(self.students, file, indent=4)

    def add_student(self):
        roll_no = input("Enter Roll Number: ")

        for student in self.students:
            if student["roll_no"] == roll_no:
                print("Student with this Roll Number already exists!")
                return

        name = input("Enter Name: ")
        age = input("Enter Age: ")
        course = input("Enter Course: ")

        student = {
            "roll_no": roll_no,
            "name": name,
            "age": age,
            "course": course
        }

        self.students.append(student)
        self.save_students()
        print("Student added successfully!")

    def view_students(self):
        if not self.students:
            print("No students found.")
            return

        print("\n--- Student Records ---")
        for student in self.students:
            print(f"""
Roll No : {student['roll_no']}
Name    : {student['name']}
Age     : {student['age']}
Course  : {student['course']}
-------------------------
""")

    def search_student(self):
        roll_no = input("Enter Roll Number to Search: ")

        for student in self.students:
            if student["roll_no"] == roll_no:
                print("\nStudent Found:")
                print(student)
                return

        print("Student not found!")

    def update_student(self):
        roll_no = input("Enter Roll Number to Update: ")

        for student in self.students:
            if student["roll_no"] == roll_no:
                student["name"] = input(
                    f"Enter New Name ({student['name']}): ") or student["name"]

                student["age"] = input(
                    f"Enter New Age ({student['age']}): ") or student["age"]

                student["course"] = input(
                    f"Enter New Course ({student['course']}): ") or student["course"]

                self.save_students()
                print("Student updated successfully!")
                return

        print("Student not found!")

    def delete_student(self):
        roll_no = input("Enter Roll Number to Delete: ")

        for student in self.students:
            if student["roll_no"] == roll_no:
                self.students.remove(student)
                self.save_students()
                print("Student deleted successfully!")
                return

        print("Student not found!")

    def menu(self):
        while True:
            print("""
========== STUDENT MANAGEMENT SYSTEM ==========
1. Add Student
2. View Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit
==============================================
""")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.view_students()
            elif choice == "3":
                self.search_student()
            elif choice == "4":
                self.update_student()
            elif choice == "5":
                self.delete_student()
            elif choice == "6":
                print("Exiting program...")
                break
            else:
                print("Invalid choice! Please try again.")


if __name__ == "__main__":
    sms = StudentManagementSystem()
    sms.menu()