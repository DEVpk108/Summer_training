import csv

library = {}

def add_book():
    try:
        book_id = input("Enter Book ID: ")
        if book_id in library:
            print("Book already exists!")
            return
        title = input("Enter Book Title: ")
        author = input("Enter Author: ")
        copies = int(input("Enter number of copies: "))
        library[book_id] = {"title": title, "author": author, "copies": copies}
        print("Book added successfully!")
    except ValueError:
        print("Invalid input! Copies must be a number.")

def display_books():
    if not library:
        print("No books in library.")
        return
    for book_id, data in library.items():
        print(f"ID: {book_id}, Title: {data['title']}, Author: {data['author']}, Copies: {data['copies']}")

def search_book():
    book_id = input("Enter Book ID to search: ")
    if book_id in library:
        print(f"Found: {library[book_id]}")
    else:
        print("Book not found.")

def issue_book():
    book_id = input("Enter Book ID to issue: ")
    if book_id in library:
        if library[book_id]["copies"] > 0:
            library[book_id]["copies"] -= 1
            print("Book issued successfully!")
        else:
            print("No copies available.")
    else:
        print("Book not found.")

def return_book():
    book_id = input("Enter Book ID to return: ")
    if book_id in library:
        library[book_id]["copies"] += 1
        print("Book returned successfully!")
    else:
        print("Book not found.")

def save_to_csv(filename="library.csv"):
    try:
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["BookID", "Title", "Author", "Copies"])
            for book_id, data in library.items():
                writer.writerow([book_id, data["title"], data["author"], data["copies"]])
        print("Library data saved to library.csv")
    except Exception as e:
        print("Error saving file:", e)

def load_from_csv(filename="library.csv"):
    try:
        with open(filename, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                library[row["BookID"]] = {
                    "title": row["Title"],
                    "author": row["Author"],
                    "copies": int(row["Copies"])
                }
        print("Library data loaded from library.csv")
    except FileNotFoundError:
        print("No saved file found.")
    except Exception as e:
        print("Error loading file:", e)

def main():
    load_from_csv()
    while True:
        print("\n--- Library Book Management System ---")
        print("1. Add Book")
        print("2. Display Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Save to CSV")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            display_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            issue_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            save_to_csv()
        elif choice == "7":
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
