from database import connect_database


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

    except ValueError:
        print("Error: Age must be a number.")

    except Exception as error:
        print("Error:", error)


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

    first_name = input(
        f"First Name ({student[2]}): "
    ).strip()

    last_name = input(
        f"Last Name ({student[3]}): "
    ).strip()

    age = input(
        f"Age ({student[4]}): "
    ).strip()

    email = input(
        f"Email ({student[5]}): "
    ).strip()

    first_name = first_name or student[2]
    last_name = last_name or student[3]
    email = email or student[5]

    try:
        age = int(age) if age else student[4]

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
        f"Delete {student[2]} {student[3]}? (yes/no): "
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

        if student:
            cursor.execute(
                "UPDATE students SET grade = ? WHERE student_id = ?",
                (grade, student_id)
            )

            connection.commit()
            print("Grade added successfully!")

        else:
            print("Student not found.")

        connection.close()

    except ValueError:
        print("Error: Grade must be a valid number.")