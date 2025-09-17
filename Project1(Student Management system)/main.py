import os

FILENAME = "students.txt"

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    dept = input("Enter department: ")
    with open(FILENAME, "a") as f:
        f.write(f"{roll},{name},{dept}\n")
    print("Student added successfully!")

def view_students():
    if not os.path.exists(FILENAME):
        print("No records found.")
        return
    with open(FILENAME, "r") as f:
        for line in f:
            roll, name, dept = line.strip().split(',')
            print(f"Roll: {roll}, Name: {name}, Department: {dept}")

def search_student():
    roll = input("Enter roll number to search: ")
    found = False
    with open(FILENAME, "r") as f:
        for line in f:
            r, name, dept = line.strip().split(',')
            if r == roll:
                print(f"Found -> Roll: {r}, Name: {name}, Department: {dept}")
                found = True
                break
    if not found:
        print("Student not found.")

def menu():
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Exit")
        choice = input("Enter choice: ")
        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            break
        else:
            print("Invalid choice!")

menu()
