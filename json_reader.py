import json
# Read JSON file
with open("student.json", "r") as file:
    data = json.load(file)
# Display student details
print("Student Details")
print("-------------------")
print("Name:", data["name"])
print("Roll Number:", data["roll_number"])
print("Course:", data["course"])
print("Marks:", data["marks"])
print("College:", data["college"])
