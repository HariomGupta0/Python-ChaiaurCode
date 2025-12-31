score = int(input("Enter your marks:"))

if score >= 101:
    print("Score need to be verified again")
    exit()

if score >=90:
    grade = 'A'
elif score >= 80:
    grade = 'B'
elif score >= 70:
    grade = "C"
elif score >= 60 :
    grade = 'D'
else:
    grade = 'F'

print("Your grade is", grade)