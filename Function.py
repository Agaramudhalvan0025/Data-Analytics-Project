
students = [
    {"Name": "Sivaram", "Marks": [85, 90, 78]},
    {"Name": "Rahul", "Marks": [35, 40, 45]},
    {"Name": "Priya", "Marks": [95, 92, 98]},
    {"Name": "Arun", "Marks": [60, 70, 65]}
]


def calculate_total(marks):
    return sum(marks)


def calculate_average(marks):
    return sum(marks) / len(marks)


grade = lambda avg: "A" if avg >= 90 else "B" if avg >= 80 else "C" if avg >= 50 else "Fail"


print("STUDENT DATA ANALYSIS")
print("----------------------")

for student in students:
    total = calculate_total(student["Marks"])
    average = calculate_average(student["Marks"])
    result = grade(average)

    print("Name:", student["Name"])
    print("Total:", total)
    print("Average:", average)
    print("Grade:", result)
    print("----------------")

# passed students
passed_students = [
    student["Name"]
    for student in students
    if calculate_average(student["Marks"]) >= 50
]

print("PASSED STUDENTS")
print(passed_students)

#  top performers
top_performers = [
    student["Name"]
    for student in students
    if calculate_average(student["Marks"]) >= 90
]

print("TOP PERFORMERS")
print(top_performers)
