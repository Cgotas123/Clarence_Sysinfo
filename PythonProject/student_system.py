import csv
import os

students = {}

def add_student(student_id, name, age, grades):
    """Add a student to the dictionary."""
    students[student_id] = {
        'name': name,
        'age': age,
        'grades': grades
    }
    print(f"Added student: {students[student_id]}")
    save_to_file('students.csv')

def update_student(student_id, name=None, age=None, grades=None):
    """Update student information."""
    if student_id in students:
        if name is not None:
            students[student_id]['name'] = name
        if age is not None:
            students[student_id]['age'] = age
        if grades is not None:
            students[student_id]['grades'] = grades
        print(f"Updated student: {students[student_id]}")
        save_to_file('students.csv')
    else:
        print("Student ID not found.")

def delete_student(student_id):
    """Delete a student from the dictionary."""
    if student_id in students:
        del students[student_id]
        print(f"Deleted student ID: {student_id}")
        save_to_file('students.csv')
    else:
        print("Student ID not found.")

def display_students():
    """Display all students."""
    if not students:
        print("No students to display.")
        return
    for student_id, info in students.items():
        print(f"\nID: {student_id}, Name: {info['name']}, Age: {info['age']}, Grades: {info['grades']}")
        for grade in info['grades']:
            print(f"  Grade: {grade}")

def save_to_file(filename):
    """Save student data to a file."""
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['ID', 'Name', 'Age', 'Grades'])
        for student_id, info in students.items():
            writer.writerow([student_id, info['name'], info['age'], ','.join(map(str, info['grades']))])

def load_from_file(filename):
    """Load student data from a file."""
    global students
    if not os.path.exists(filename):
        print("File not found. Starting with an empty student list.")
        return

    with open(filename, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            student_id = row['ID']
            name = row['Name']
            age = row['Age']
            grades = row['Grades']

            if age:
                age = int(age)
            else:
                print(f"Skipping student ID {student_id}: Age is missing.")
                continue

            if grades:
                grades = list(map(float, grades.split(',')))
            else:
                print(f"Skipping student ID {student_id}: Grades are missing.")
                continue

            students[student_id] = {'name': name, 'age': age, 'grades': grades}
    print("Data loaded from file.")

def get_grades_input(prompt):
    """Get and validate grades input from the user."""
    while True:
        grades_input = input(prompt)
        try:
            grades = list(map(float, grades_input.split(',')))
            return grades
        except ValueError:
            print("Invalid input. Please enter grades as comma-separated numbers.")

def main():
    load_from_file('students.csv')

    while True:
        print("\n===== Student Information System =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Save to File")
        print("6. Load from File")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            student_id = input("Enter student ID: ")
            name = input("Enter student name: ")
            age = int(input("Enter student age: "))
            grades = get_grades_input("Enter student grades (comma-separated): ")
            add_student(student_id, name, age, grades)

        elif choice == '2':
            display_students()

        elif choice == '3':
            student_id = input("Enter student ID to update: ")
            name = input("New name (leave blank to keep current): ") or None
            age_input = input("New age (leave blank to keep current): ")
            age = int(age_input) if age_input else None
            grades_input = input("New grades (leave blank to keep current): ")
            grades = list(map(float, grades_input.split(','))) if grades_input else None
            update_student(student_id, name, age, grades)

        elif choice == '4':
            student_id = input("Enter student ID to delete: ")
            delete_student(student_id)

        elif choice == '5':
            save_to_file('students.csv')

        elif choice == '6':
            load_from_file('students.csv')

        elif choice == '7':
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()