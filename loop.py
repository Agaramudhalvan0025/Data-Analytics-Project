

students = [
    {"Name": "Sivaram", "Marks": 85},
    {"Name": "Rahul", "Marks": 35},
    {"Name": "Priya", "Marks": 95},
    {"Name": "Arun", "Marks": 42},
    {"Name": "Divya", "Marks": 90}
]


print("PASS / FAIL STUDENTS")
print("----------------------")

for student in students:
    if student["Marks"] >= 50:
        print(student["Name"], "- Pass")
    else:
        print(student["Name"], "- Fail")


print("\nTOP PERFORMERS")
print("----------------------")

for student in students:
    if student["Marks"] >= 90:
        print(student["Name"], "-", student["Marks"], "Marks")


total = 0

for student in students:
    total += student["Marks"]

average = total / len(students)

print("\nClass Average:", average)
