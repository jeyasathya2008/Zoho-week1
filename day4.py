
def check_prime(num):
    if num < 2:
        return False

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False

    return True


number = int(input("Enter a number: "))

if check_prime(number):
    print("Prime Number")
else:
    print("Not a Prime Number")


# 2. Fibonacci Series
n = int(input("\nEnter number of terms: "))

a, b = 0, 1

print("Fibonacci Series:")

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

print()


# 3. Function to find factorial
def factorial(num):
    result = 1

    for i in range(1, num + 1):
        result *= i

    return result


number = int(input("\nEnter a number for factorial: "))

if number < 0:
    print("Factorial is not defined for negative numbers")
else:
    print("Factorial:", factorial(number))


print("\nZOHO DAY 4 COMPLETED!")

# ZOHO - DAY 5
# Student Management System

students = []

def add_student():
    name = input("Enter student name: ")
    marks = float(input("Enter student marks: "))

    students.append({
        "name": name,
        "marks": marks
    })

    print("Student added successfully!")


def view_students():
    if not students:
        print("No student records found.")
        return

    print("\n--- STUDENT RECORDS ---")

    for student in students:
        print("Name:", student["name"])
        print("Marks:", student["marks"])
        print("-------------------")


def calculate_average():
    if not students:
        print("No records available.")
        return

    total = sum(student["marks"] for student in students)
    average = total / len(students)

    print("Average Marks:", round(average, 2))


while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Calculate Average")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        calculate_average()

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Try again.")
