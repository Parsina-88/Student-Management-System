import unittest
import sqlite3
import os
import tempfile


class TestStudentManagement(unittest.TestCase):

    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(delete=False)
        self.database_path = self.temp_file.name
        self.temp_file.close()

        self.connection = sqlite3.connect(self.database_path)
        self.cursor = self.connection.cursor()

        self.cursor.execute("""
            CREATE TABLE students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT UNIQUE NOT NULL,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                age INTEGER,
                email TEXT,
                grade REAL
            )
        """)

        self.connection.commit()

    def tearDown(self):
        self.connection.close()
        os.remove(self.database_path)

    def test_add_student(self):
        self.cursor.execute("""
            INSERT INTO students
            (student_id, first_name, last_name, age, email)
            VALUES (?, ?, ?, ?, ?)
        """, ("1001", "Sara", "Afri", 20, "sara@example.com"))

        self.connection.commit()

        self.cursor.execute(
            "SELECT * FROM students WHERE student_id = ?",
            ("1001",)
        )

        student = self.cursor.fetchone()

        self.assertIsNotNone(student)
        self.assertEqual(student[2], "Sara")

    def test_view_students(self):
        self.cursor.execute("""
            INSERT INTO students
            (student_id, first_name, last_name)
            VALUES (?, ?, ?)
        """, ("1002", "Ali", "Ahmadi"))

        self.connection.commit()

        self.cursor.execute("SELECT * FROM students")
        students = self.cursor.fetchall()

        self.assertEqual(len(students), 1)

    def test_search_student(self):
        self.cursor.execute("""
            INSERT INTO students
            (student_id, first_name, last_name)
            VALUES (?, ?, ?)
        """, ("1003", "Reza", "Karimi"))

        self.connection.commit()

        self.cursor.execute(
            "SELECT * FROM students WHERE student_id = ?",
            ("1003",)
        )

        student = self.cursor.fetchone()

        self.assertIsNotNone(student)
        self.assertEqual(student[1], "1003")

    def test_update_student(self):
        self.cursor.execute("""
            INSERT INTO students
            (student_id, first_name, last_name)
            VALUES (?, ?, ?)
        """, ("1004", "Ali", "Ahmadi"))

        self.cursor.execute("""
            UPDATE students
            SET first_name = ?
            WHERE student_id = ?
        """, ("Reza", "1004"))

        self.connection.commit()

        self.cursor.execute(
            "SELECT first_name FROM students WHERE student_id = ?",
            ("1004",)
        )

        student = self.cursor.fetchone()

        self.assertEqual(student[0], "Reza")

    def test_delete_student(self):
        self.cursor.execute("""
            INSERT INTO students
            (student_id, first_name, last_name)
            VALUES (?, ?, ?)
        """, ("1005", "Sara", "Afri"))

        self.cursor.execute(
            "DELETE FROM students WHERE student_id = ?",
            ("1005",)
        )

        self.connection.commit()

        self.cursor.execute(
            "SELECT * FROM students WHERE student_id = ?",
            ("1005",)
        )

        student = self.cursor.fetchone()

        self.assertIsNone(student)

    def test_add_grade(self):
        self.cursor.execute("""
            INSERT INTO students
            (student_id, first_name, last_name)
            VALUES (?, ?, ?)
        """, ("1006", "Mina", "Ahmadi"))

        self.cursor.execute("""
            UPDATE students
            SET grade = ?
            WHERE student_id = ?
        """, (18.5, "1006"))

        self.connection.commit()

        self.cursor.execute(
            "SELECT grade FROM students WHERE student_id = ?",
            ("1006",)
        )

        student = self.cursor.fetchone()

        self.assertEqual(student[0], 18.5)

    def test_calculate_average(self):
        grades = [18, 16, 20]

        for index, grade in enumerate(grades):
            self.cursor.execute("""
                INSERT INTO students
                (student_id, first_name, last_name, grade)
                VALUES (?, ?, ?, ?)
            """, (str(2000 + index), "Test", "Student", grade))

        self.connection.commit()

        self.cursor.execute("""
            SELECT AVG(grade) FROM students
            WHERE grade IS NOT NULL
        """)

        average = self.cursor.fetchone()[0]

        self.assertEqual(average, 18.0)


if __name__ == "__main__":
    unittest.main()