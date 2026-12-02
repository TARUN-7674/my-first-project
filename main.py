print("STUDENT GRADE CALCULATOR")
name = input("enter student name: ")
m1 = int(input("enter marks of subject 1: "))
m2 = int(input("enter marks of the subject 2: "))
m3 = int(input("enter marks of the subject 3: "))
total = m1 + m2 + m3
average = total / 3
print("n\Student Name:", name)
print("Total:", total)
print("Average:", average)
if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 60:
    print("Grade: C")
elif average >= 40:
    print("Grade: D")
else:
    print("Grade: Fail")