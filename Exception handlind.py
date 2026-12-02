List Index Handling
students = ["Arun", "Bala", "Chitra", "David", "Priya"]

try:
    index = int(input("Enter index number (0-4): "))

    print("Student Name:", students[index])

except ValueError:
    print("Please enter a valid number!")

except IndexError:
    print("Invalid index! Please enter index between 0 and 4.")


Student Details

name = input("Enter student name: ")
age = input("Enter student age: ")
course = input("Enter course: ")

file = open("student.txt", "w")

file.write("Student Name: " + name + "\n")
file.write("Age: " + age + "\n")
file.write("Course: " + course + "\n")

file.close()

print("\nStudent details saved successfully!")

file = open("student.txt", "r")

print("\nStudent Details:")
print(file.read())

file.close()


Multiple Lines
sentences = [
    "Python is a programming language.",
    "Python is easy to learn.",
    "Python supports OOP concepts.",
    "Python is used in data science.",
    "Python is a popular language."
]

file = open("notes.txt", "w")

for sentence in sentences:
    file.write(sentence + "\n")

file.close()

file = open("notes.txt", "r")

content = file.readlines()

print("File Contents:")

for line in content:
    print(line.strip())

print("\nTotal Number of Lines:", len(content))

file.close()

