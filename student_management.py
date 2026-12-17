import csv
import os
FILE = "students.csv"
# Read student data
def read_students():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r", newline="") as file:
        return list(csv.DictReader(file))
# Save student data
def save_students(students):
    with open(FILE, "w", newline="") as file:
        fields = ["roll_number", "name", "marks"]
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(students)
while True:
    print("\n--- STUDENT MANAGEMENT SYSTEM ---")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Delete Student")
    print("4. Display Students")
    print("5. Exit")
    choice = input("Enter your choice: ")
    students = read_students()
    if choice == "1":
        roll = input("Enter Roll Number: ")
        if any(s["roll_number"] == roll for s in students):
            print("Roll Number Already Exists!")
            continue
        name = input("Enter Student Name: ")
        marks = input("Enter Marks: ")
        students.append({
            "roll_number": roll,
            "name": name,
            "marks": marks
        })
        save_students(students)
        print("Student Added Successfully!")
    elif choice == "2":
        roll = input("Enter Roll Number to Search: ")
        found = False
        for student in students:
            if student["roll_number"] == roll:
                print("Student Name:", student["name"])
                print("Marks:", student["marks"])
                found = True
                break
        if not found:
            print("Student Not Found!")
    elif choice == "3":
        roll = input("Enter Roll Number to Delete: ")
        updated = [
            s for s in students
            if s["roll_number"] != roll
        ]
        if len(updated) < len(students):
            save_students(updated)
            print("Student Deleted Successfully!")
        else:
            print("Student Not Found!")
    elif choice == "4":
        if students:
            for student in students:
                print("\nRoll Number:", student["roll_number"])
                print("Name:", student["name"])
                print("Marks:", student["marks"])
        else:
            print("No Student Records Found!")
    elif choice == "5":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")
