NAME=input("ENTER YOUR NAME:")

MATHS=int(input("enter marks for maths:"))
CHEMISTRY=int(input("enter marks for chemistry:"))
PYTHON=int(input("enter marks for python:"))
PHYSICS=int(input("enter marks for physics:"))
MECHANICS=int(input("enter marks for mechanics:"))

TOTAL=MATHS+CHEMISTRY+PYTHON+PHYSICS+MECHANICS
PERCENTAGE=(TOTAL/250)*100

print("STUDENT NAME:",NAME)
print("TOTAL:",TOTAL)
print("PERCENTAGE:",PERCENTAGE)

if PERCENTAGE >=90:
    print("GRADE A")
elif PERCENTAGE>=75:
    print("GRADE B")
elif PERCENTAGE>=60:
    print("GRADE C")
elif PERCENTAGE>=35:
    print("GRADE D")
else: 
    print("FAIL")