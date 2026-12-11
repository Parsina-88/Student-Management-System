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


# Close Database Connection
def close_database(connection):
    connection.close()