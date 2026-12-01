student_grades = {
    "Alice": "A",
    "Bob": "B",
    "Charlie": "C"
}

def get_choice():
    while True:
        try:
            choice = int(input("Enter your choice: "))

            if  1 <= choice <= 4:
                return choice

        except ValueError:
            print("Invalid input! Please enter an integer.\n")


while True:
    print("\n------ Student Grades Menu ------")
    print("1. Add a new student & grade")
    print("2. Update an existing student's grade")
    print("3. Print all student grades")
    print("4. Exit")

    choice = get_choice()

    if choice == 1:
        name = input("Enter new student name: ").strip()

        if name in student_grades:
            print(f"\n{name} already exists. Use option 2 to update their grade.")
        elif not name:
            print("\nStudent name cannot be empty.")
        else:
            grade = input(f"Enter grade for {name}: ").strip().upper()
            student_grades[name] = grade
            print(f"\nAdded {name} with grade {grade}.")

    elif choice == 2:
        name = input("Enter existing student name: ").strip()

        if name in student_grades:
            grade = input(f"Enter new grade for {name}: ").strip().upper()
            student_grades[name] = grade
            print(f"\nUpdated {name}'s grade to {grade}.")
        else:
            print(f"\n{name} not found in records. Use option 1 to add them.")

    elif choice == 3:
        print("\nAll Student Grades:")

        if not student_grades:
            print("No records found.")
        else:
            for student, grade in student_grades.items():
                print(f"- {student}: {grade}")

    elif choice == 4:
        print("\nExiting program.")
        break
