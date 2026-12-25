
# Task 2: Student Grades

students = {
    "Rahul": 85,
    "Priya": 92,
    "Amit": 78
}

while True:
    print("\n--- Student Grade Management ---")
    print("1. Add New Student")
    print("2. Update Student Grade")
    print("3. Display All Grades")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")

        if name in students:
            print("Student already exists!")
        else:
            grade = int(input("Enter student grade: "))
            students[name] = grade
            print("Student added successfully!")

    elif choice == "2":
        name = input("Enter student name: ")

        if name in students:
            grade = int(input("Enter new grade: "))
            students[name] = grade
            print("Grade updated successfully!")
        else:
            print("Student not found!")

    elif choice == "3":
        print("\nStudent Grades:")

        for name, grade in students.items():
            print(name, ":", grade)

    elif choice == "4":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")

