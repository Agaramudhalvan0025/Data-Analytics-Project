name = str(input("Enter your name: "))

m1 = int(input("Enter marks for subject 1:"))
m2 = int(input("Enter marks for subject 2:"))
m3 = int(input("Enter marks for subject 3:"))
m4 = int(input("Enter marks for subject 4:"))


total = m1 + m2 + m3 + m4


average = total / 4

if average >= 90:
    grade = "A" 

elif average >= 80:
    grade = "B"

elif average >= 70:
    grade = "C" 

elif average >= 60:
    grade = "D"

else:
    grade = "F"


print("Name:", name)
print("Total Marks:", total)
print("Average Marks:", average)
print("Grade:", grade)
