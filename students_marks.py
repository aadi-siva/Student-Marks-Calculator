a = int(input("Enter the mark of chemistry: "))
b = int(input("Enter the mark of python: "))
c = int(input("Enter the mark of maths: "))

totalmark = a + b + c
average = totalmark / 3

print("Average:", average)

if average >= 80:
    print("Grade A")
elif average >= 60:
    print("Grade B")
else:
    print("Grade C")