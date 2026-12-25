# Task 1: Grade Checker

score = int(input("Enter your score: "))

if score < 0 or score > 100:
    print("Invalid score! Enter a score between 0 and 100.")
elif score >= 90:
    print("Your Grade is: A")
elif score >= 80:
    print("Your Grade is: B")
elif score >= 70:
    print("Your Grade is: C")
elif score >= 60:
    print("Your Grade is: D")
else:
    print("Your Grade is: F")

