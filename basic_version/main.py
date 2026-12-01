
number_of_students = int(input("Enter the number of students: "))
while number_of_students <= 0:
    number_of_students = int(input("Please enter a valid number: "))

students = []
# Collect student information
for i in range(number_of_students):
    student = {}
    name = input(f"Enter the name of student {i+1}: ").strip()
    while name == "":
        print("Invalid name. Please try again.")
        name = input(f"Enter the name of student {i+1}: ").strip()

    age = int(input(f"Enter the age of student {i+1}: "))
    while age <= 0:
        print("Invalid age. Age must be greater than 0.")
        age = int(input("Enter a valid age: "))

    grade = float(input(f"Enter the grade of student {i+1}: "))
    while grade < 0 or grade > 20:
        print("Invalid grade. The grade must be between 0 and 20.")
        grade = float(input("Enter a valid grade: "))

    student["name"] = name
    student["age"] = age
    student["grade"] = grade
    students.append(student)

# Display all students
print("\n========== STUDENTS LIST ==========")

for i in range(len(students)):
    print(f"\nStudent {i+1}:")
    print(f"Name: {students[i]['name']} | Age: {students[i]['age']} | Grade: {students[i]['grade']}")

# Calculate statistics
best_grade = students[0]["grade"]
best_students = []

total_grades = 0
admitted_count = 0
not_admitted_count = 0

for student in students:
    total_grades += student["grade"]

    if student["grade"] > best_grade:
        best_grade = student["grade"]
        best_students = [student["name"]]
    elif student["grade"] == best_grade:
        best_students.append(student["name"])

    if student["grade"] >= 10:
        admitted_count += 1
    else:
        not_admitted_count += 1

average_grade = total_grades/number_of_students
success_rate = (admitted_count/number_of_students)*100


# Display results
print("\n" + "=" * 35)
print("         STUDENT STATISTICS")
print("=" * 35)

print(f"\nBest grade: {best_grade}")
print("Top-performing student(s):")

for name in best_students:
    print(f"- {name}")

print(f"\nAverage grade: {average_grade:.2f}")
print(f"Admitted students: {admitted_count}")
print(f"Non-admitted students: {not_admitted_count}")
print(f"Success rate: {success_rate:.2f}%")

print("=" * 35)
