import sqlite3


# Connect to Database
def connect_database():
    connection = sqlite3.connect("students.db")
    return connection


# Create Students Table
def create_table():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT UNIQUE NOT NULL,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            age INTEGER,
            email TEXT,
            grade REAL
        )
    """)

    connection.commit()
    connection.close()


# Add New Student
def add_student():
    print("\n--- Add New Student ---")

    student_id = input("Enter Student ID: ").strip()
    first_name = input("Enter First Name: ").strip()
    last_name = input("Enter Last Name: ").strip()
    age = input("Enter Age: ").strip()
    email = input("Enter Email: ").strip()

    if not student_id or not first_name or not last_name:
        print("Error: Required fields cannot be empty.")
        return

    try:
        age = int(age) if age else None

        connection = connect_database()
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO students
            (student_id, first_name, last_name, age, email)
            VALUES (?, ?, ?, ?, ?)
        """, (student_id, first_name, last_name, age, email))

        connection.commit()
        connection.close()

        print("Student added successfully!")

    except sqlite3.IntegrityError:
        print("Error: Student ID already exists.")

    except ValueError:
        print("Error: Age must be a number.")


# View All Students
def view_students():
    print("\n--- Student List ---")

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    connection.close()

    if not students:
        print("No students found.")
        return

    for student in students:
        print("-" * 40)
        print(f"Database ID: {student[0]}")
        print(f"Student ID: {student[1]}")
        print(f"Name: {student[2]} {student[3]}")
        print(f"Age: {student[4]}")
        print(f"Email: {student[5]}")
        print(f"Grade: {student[6]}")


# Search Student
def search_student():
    print("\n--- Search Student ---")

    student_id = input("Enter Student ID: ").strip()

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE student_id = ?",
        (student_id,)
    )

    student = cursor.fetchone()
    connection.close()

    if student:
        print("\nStudent Found!")
        print(f"Student ID: {student[1]}")
        print(f"Name: {student[2]} {student[3]}")
        print(f"Age: {student[4]}")
        print(f"Email: {student[5]}")
        print(f"Grade: {student[6]}")
    else:
        print("Student not found.")


# Update Student
def update_student():
    print("\n--- Update Student ---")

    student_id = input("Enter Student ID to update: ").strip()

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE student_id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if not student:
        connection.close()
        print("Student not found.")
        return

    print("Leave a field empty to keep its current value.")

    first_name = input(f"First Name ({student[2]}): ").strip()
    last_name = input(f"Last Name ({student[3]}): ").strip()
    age = input(f"Age ({student[4]}): ").strip()
    email = input(f"Email ({student[5]}): ").strip()

    first_name = first_name or student[2]
    last_name = last_name or student[3]
    email = email or student[5]

    try:
        if age:
            age = int(age)
        else:
            age = student[4]

        cursor.execute("""
            UPDATE students
            SET first_name = ?, last_name = ?, age = ?, email = ?
            WHERE student_id = ?
        """, (first_name, last_name, age, email, student_id))

        connection.commit()
        print("Student updated successfully!")

    except ValueError:
        print("Error: Age must be a number.")

    finally:
        connection.close()


# Delete Student
def delete_student():
    print("\n--- Delete Student ---")

    student_id = input("Enter Student ID to delete: ").strip()

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE student_id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if not student:
        connection.close()
        print("Student not found.")
        return

    confirmation = input(
        f"Are you sure you want to delete {student[2]} {student[3]}? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        cursor.execute(
            "DELETE FROM students WHERE student_id = ?",
            (student_id,)
        )

        connection.commit()
        print("Student deleted successfully!")
    else:
        print("Delete operation cancelled.")

    connection.close()


# Add Student Grade
def add_grade():
    print("\n--- Add Student Grade ---")

    student_id = input("Enter Student ID: ").strip()

    try:
        grade = float(input("Enter Grade (0-20): "))

        if not 0 <= grade <= 20:
            print("Error: Grade must be between 0 and 20.")
            return

        connection = connect_database()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM students WHERE student_id = ?",
            (student_id,)
        )

        student = cursor.fetchone()

        if not student:
            print("Student not found.")
        else:
            cursor.execute(
                "UPDATE students SET grade = ? WHERE student_id = ?",
                (grade, student_id)
            )

            connection.commit()
            print("Grade added successfully!")

        connection.close()

    except ValueError:
        print("Error: Grade must be a valid number.")


# Calculate Average Grade
def calculate_average():
    print("\n--- Calculate Average Grade ---")

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT AVG(grade)
        FROM students
        WHERE grade IS NOT NULL
    """)

    average = cursor.fetchone()[0]
    connection.close()

    if average is None:
        print("No grades available.")
    else:
        print(f"Average Grade: {average:.2f}")


# Main Menu
def main_menu():
    while True:
        print("\n" + "=" * 40)
        print("     STUDENT MANAGEMENT SYSTEM")
        print("=" * 40)

        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Add Student Grade")
        print("7. Calculate Average Grade")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            add_grade()

        elif choice == "7":
            calculate_average()

        elif choice == "8":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice. Please try again.")


# Program Entry Point
if __name__ == "__main__":
    create_table()
    main_menu()