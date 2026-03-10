import json
import os


class Student:
    def __init__(self, student_id, name, grade):
        self.id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "grade": self.grade
        }


class StudentManager:
    def __init__(self, file_name="students.json"):
        self.file_name = file_name
        self.students = []
        self.load_students()

    def load_students(self):
        if os.path.exists(self.file_name):
            with open(self.file_name, "r") as file:
                data = json.load(file)
                self.students = data
        else:
            self.students = []

    def save_students(self):
        with open(self.file_name, "w") as file:
            json.dump(self.students, file, indent=4)

    def add_student(self):
        student_id = input("Enter Student ID: ")

        for s in self.students:
            if s["id"] == student_id:
                print("Student ID already exists.")
                return

        name = input("Enter Name: ")
        grade = input("Enter Grade: ")

        student = Student(student_id, name, grade)
        self.students.append(student.to_dict())
        self.save_students()

        print("Student added successfully.")

    def list_students(self):
        if not self.students:
            print("No students found.")
            return

        print("\nStudent List")
        print("-" * 30)

        for s in self.students:
            print(f"ID: {s['id']} | Name: {s['name']} | Grade: {s['grade']}")

    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")

        for s in self.students:
            if s["id"] == student_id:
                self.students.remove(s)
                self.save_students()
                print("Student deleted.")
                return

        print("Student not found.")

    def update_student(self):
        student_id = input("Enter Student ID to update: ")

        for s in self.students:
            if s["id"] == student_id:
                new_name = input("Enter new name: ")
                new_grade = input("Enter new grade: ")

                s["name"] = new_name
                s["grade"] = new_grade

                self.save_students()
                print("Student updated.")
                return

        print("Student not found.")


def main():
    manager = StudentManager()

    while True:
        print("\nStudent Management System")
        print("1. Add Student")
        print("2. List Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            manager.add_student()
        elif choice == "2":
            manager.list_students()
        elif choice == "3":
            manager.update_student()
        elif choice == "4":
            manager.delete_student()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()