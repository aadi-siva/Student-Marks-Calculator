
# Student Marks Calculator

# Get marks from the user
maths = float(input("Enter Mathematics marks: "))
physics = float(input("Enter Physics marks: "))
chemistry = float(input("Enter Chemistry marks: "))

# Calculate total and average
total = maths + physics + chemistry
average = total / 3

# Assign grade
if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

# Display results
print("\n----- Student Marks Result -----")
print("Total Marks:", total)
print("Average Marks:", round(average, 2))
print("Grade:", grade)
