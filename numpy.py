
import numpy as np

marks = np.array([85, 90, 78, 92, 65, 45, 88, 95])

print("STUDENT MARKS")
print(marks)

# Indexing
print("\nINDEXING")
print("First Mark:", marks[0])
print("Last Mark:", marks[-1])

# Slicing
print("\nSLICING")
print("First 4 Marks:", marks[:4])
print("Marks from index 2 to 5:", marks[2:6])

# Mathematical Operations
print("\nMATHEMATICAL OPERATIONS")
print("Addition:", marks + 5)
print("Subtraction:", marks - 5)
print("Multiplication:", marks * 2)
print("Division:", marks / 2)

# Statistical Analysis
print("\nDATA ANALYSIS")
print("Total Marks:", np.sum(marks))
print("Average Marks:", np.mean(marks))
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))
print("Standard Deviation:", np.std(marks))

# Identify Passed Students
passed = marks[marks >= 50]

print("\nPASSED STUDENTS MARKS")
print(passed)

# Identify Top Performers
top = marks[marks >= 90]

print("\nTOP PERFORMERS")
print(top)
