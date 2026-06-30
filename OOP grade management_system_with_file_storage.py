import csv

class Student:
    def __init__(self, roll, name):
        self.roll = roll
        self.name = name
        self.grades = {}

    def add_grade(self, subject, grade):
        self.grades[subject] = grade

    def update_grade(self, subject, grade):
        if subject in self.grades:
            self.grades[subject] = grade
        else:
            print("Subject not found.")

    def __str__(self):
        return f"Roll: {self.roll}, Name: {self.name}, Grades: {self.grades}"


class GradeManagementSystem:
    def __init__(self):
        self.students = {}

    def add_student(self, roll, name):
        if roll in self.students:
            print("Student already exists.")
        else:
            self.students[roll] = Student(roll, name)
            print("Student added successfully.")

    def add_grade(self, roll, subject, grade):
        if roll in self.students:
            self.students[roll].add_grade(subject, grade)
            print("Grade added successfully.")
        else:
            print("Student not found.")

    def update_grade(self, roll, subject, grade):
        if roll in self.students:
            self.students[roll].update_grade(subject, grade)
            print("Grade updated successfully.")
        else:
            print("Student not found.")

    def display_students(self):
        if not self.students:
            print("No student records found.")
        else:
            for student in self.students.values():
                print(student)

    def save_to_csv(self, filename="grades.csv"):
        try:
            with open(filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Roll", "Name", "Subject", "Grade"])
                for student in self.students.values():
                    for subject, grade in student.grades.items():
                        writer.writerow([student.roll, student.name, subject, grade])
            print("Data saved to grades.csv")
        except Exception as e:
            print("Error saving file:", e)

    def load_from_csv(self, filename="grades.csv"):
        try:
            with open(filename, "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    roll = row["Roll"]
                    name = row["Name"]
                    subject = row["Subject"]
                    grade = row["Grade"]
                    if roll not in self.students:
                        self.students[roll] = Student(roll, name)
                    self.students[roll].add_grade(subject, grade)
            print("Data loaded from grades.csv")
        except FileNotFoundError:
            print("No saved file found.")
        except Exception as e:
            print("Error loading file:", e)


def main():
    system = GradeManagementSystem()
    system.load_from_csv()

    while True:
        print("\n--- OOP Grade Management System ---")
        print("1. Add Student")
        print("2. Add Grade")
        print("3. Update Grade")
        print("4. Display Students")
        print("5. Save to CSV")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            roll = input("Enter Roll Number: ")
            name = input("Enter Name: ")
            system.add_student(roll, name)
        elif choice == "2":
            roll = input("Enter Roll Number: ")
            subject = input("Enter Subject: ")
            grade = input("Enter Grade: ")
            system.add_grade(roll, subject, grade)
        elif choice == "3":
            roll = input("Enter Roll Number: ")
            subject = input("Enter Subject: ")
            grade = input("Enter New Grade: ")
            system.update_grade(roll, subject, grade)
        elif choice == "4":
            system.display_students()
        elif choice == "5":
            system.save_to_csv()
        elif choice == "6":
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
