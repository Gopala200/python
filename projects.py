"""
Python Mini Project: Student Report Generator
"""

try:
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    math = int(input("Enter Math marks: "))
    science = int(input("Enter Science marks: "))
    english = int(input("Enter English marks: "))

    print("Student details captured successfully")

except ValueError:
    print("Please enter numeric values for marks")
    print("Invalid marks entered")
    exit()

total = math + science + english
average = total / 3

if average >= 40:
    result = "PASS"
else:
    result = "FAIL"

print("\n--- Student Report ---")
print("Name:", name)
print("Roll No:", roll)
print("Total Marks:", total)
print("Average:", average)
print("Result:", result)

with open("student_report.txt", "a") as file:
    file.write(f"\nName: {name}\n")
    file.write(f"Roll: {roll}\n")
    file.write(f"Total: {total}\n")
    file.write(f"Average: {average}\n")
    file.write(f"Result: {result}\n")
    file.write("----------------------\n")

print("Student report saved successfully")


print("\nReport generated successfully!")

