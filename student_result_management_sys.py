import csv

students = {}

def add_student():
    try:
        roll = input("Enter Roll Number: ")
        if roll in students:
            print("Student already exists!")
            return
        name = input("Enter Name: ")
        marks = {}
        subjects = ["Math", "Science", "English"]
        for subject in subjects:
            marks[subject] = int(input(f"Enter marks for {subject}: "))
        students[roll] = {"name": name, "marks": marks}
        print("Student added successfully!")
    except ValueError:
        print("Invalid input! Marks must be numbers.")

def display_students():
    if not students:
        print("No student records found.")
        return
    for roll, data in students.items():
        print(f"Roll: {roll}, Name: {data['name']}, Marks: {data['marks']}")

def search_student():
    roll = input("Enter Roll Number to search: ")
    if roll in students:
        print(f"Found: {students[roll]}")
    else:
        print("Student not found.")

def update_marks():
    roll = input("Enter Roll Number to update: ")
    if roll in students:
        subject = input("Enter subject to update: ")
        if subject in students[roll]["marks"]:
            try:
                new_marks = int(input("Enter new marks: "))
                students[roll]["marks"][subject] = new_marks
                print("Marks updated successfully!")
            except ValueError:
                print("Invalid input! Marks must be numbers.")
        else:
            print("Subject not found.")
    else:
        print("Student not found.")

def save_to_csv(filename="students.csv"):
    try:
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Roll", "Name", "Math", "Science", "English"])
            for roll, data in students.items():
                writer.writerow([roll, data["name"],
                                 data["marks"]["Math"],
                                 data["marks"]["Science"],
                                 data["marks"]["English"]])
        print("Data saved to students.csv")
    except Exception as e:
        print("Error saving file:", e)

def load_from_csv(filename="students.csv"):
    try:
        with open(filename, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                students[row["Roll"]] = {
                    "name": row["Name"],
                    "marks": {
                        "Math": int(row["Math"]),
                        "Science": int(row["Science"]),
                        "English": int(row["English"])
                    }
                }
        print("Data loaded from students.csv")
    except FileNotFoundError:
        print("No saved file found.")
    except Exception as e:
        print("Error loading file:", e)

def main():
    load_from_csv()
    while True:
        print("\n--- Student Result Management System ---")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Marks")
        print("5. Save to CSV")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_marks()
        elif choice == "5":
            save_to_csv()
        elif choice == "6":
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
