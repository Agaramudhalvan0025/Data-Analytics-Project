


# List
marks = [85, 90, 78, 92, 88]

# Tuple
student_info = ("Sivaram", 21, "B.Sc Data Analytics")

# Dictionary
student = {
    "Name": student_info[0],
    "Age": student_info[1],
    "Course": student_info[2],
    "Marks": marks
}

# Set
student_names = {"Siva", "Rahul", "Priya", "Siva"}


total = sum(student["Marks"])
average = total / len(student["Marks"])
highest = max(student["Marks"])
lowest = min(student["Marks"])




print("STUDENT RECORD")
print("--------------------")
print("Name:", student["Name"])
print("Age:", student["Age"])
print("Course:", student["Course"])
print("Marks:", student["Marks"])

print("\nANALYSIS")
print("--------------------")
print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)


print("\nUnique Student Names:", student_names)