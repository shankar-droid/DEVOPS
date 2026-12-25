
# Task 3: Write to a File

file = open("student_data.txt", "w")

file.write("Welcome to Python File Handling!\n")
file.write("This file was created using Python.\n")
file.write("We are learning how to write data into a file.\n")

file.close()

print("Data written to file successfully!")

