import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from pathlib import Path

DB = Path(__file__).with_name("students.db")


def connect():
    return sqlite3.connect(DB)


def setup():
    with connect() as con:
        con.execute("""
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


def refresh():
    for item in table.get_children():
        table.delete(item)

    with connect() as con:
        rows = con.execute(
            "SELECT student_id, first_name, last_name, age, email, grade FROM students"
        ).fetchall()

    for row in rows:
        table.insert("", "end", values=row)


def add_student():
    try:
        with connect() as con:
            con.execute("""
                INSERT INTO students
                (student_id, first_name, last_name, age, email)
                VALUES (?, ?, ?, ?, ?)
            """, (
                id_entry.get(),
                first_entry.get(),
                last_entry.get(),
                age_entry.get() or None,
                email_entry.get()
            ))

        refresh()
        messagebox.showinfo("Success", "Student added successfully!")
        clear_fields()

    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "This Student ID already exists!")
    except Exception as e:
        messagebox.showerror("Error", str(e))


def select_student(event):
    selected = table.selection()
    if not selected:
        return

    values = table.item(selected[0], "values")
    entries = [id_entry, first_entry, last_entry, age_entry, email_entry]

    for entry, value in zip(entries, values[:5]):
        entry.delete(0, tk.END)
        entry.insert(0, value)


def update_student():
    try:
        with connect() as con:
            con.execute("""
                UPDATE students
                SET first_name=?, last_name=?, age=?, email=?
                WHERE student_id=?
            """, (
                first_entry.get(),
                last_entry.get(),
                age_entry.get() or None,
                email_entry.get(),
                id_entry.get()
            ))

        refresh()
        messagebox.showinfo("Success", "Student updated!")
        clear_fields()

    except Exception as e:
        messagebox.showerror("Error", str(e))


def delete_student():
    sid = id_entry.get()

    if not sid:
        messagebox.showwarning("Warning", "Enter or select a Student ID.")
        return

    if messagebox.askyesno("Confirm", "Delete this student?"):
        with connect() as con:
            con.execute(
                "DELETE FROM students WHERE student_id=?", (sid,)
            )
        refresh()
        clear_fields()


def search_student():
    sid = id_entry.get()

    for item in table.get_children():
        table.delete(item)

    with connect() as con:
        rows = con.execute("""
            SELECT student_id, first_name, last_name, age, email, grade
            FROM students
            WHERE student_id LIKE ?
        """, (f"%{sid}%",)).fetchall()

    for row in rows:
        table.insert("", "end", values=row)


def add_grade():
    sid = id_entry.get()

    if not sid:
        messagebox.showwarning("Warning", "Enter or select a Student ID.")
        return

    grade = simpledialog.askfloat(
        "Add Grade",
        "Enter student grade (0-20):",
        parent=root,
        minvalue=0,
        maxvalue=20
    )

    if grade is None:
        return

    with connect() as con:
        con.execute(
            "UPDATE students SET grade=? WHERE student_id=?",
            (grade, sid)
        )

    refresh()
    messagebox.showinfo("Success", "Grade added!")
def average_grade():
    with connect() as con:
        result = con.execute(
            "SELECT AVG(grade) FROM students WHERE grade IS NOT NULL"
        ).fetchone()[0]

    if result is None:
        messagebox.showinfo("Average Grade", "No grades recorded yet.")
    else:
        messagebox.showinfo("Average Grade", f"Class Average: {result:.2f}")


def clear_fields():
    for entry in [id_entry, first_entry, last_entry, age_entry, email_entry]:
        entry.delete(0, tk.END)


setup()

root = tk.Tk()
root.title("Student Management System")
root.geometry("1050x650")
root.configure(bg="#eef2f7")

title = tk.Label(
    root,
    text="STUDENT MANAGEMENT SYSTEM",
    font=("Arial", 23, "bold"),
    bg="#1e293b",
    fg="white",
    pady=18
)
title.pack(fill="x")

form = tk.Frame(root, bg="#eef2f7", padx=20, pady=15)
form.pack(fill="x")

labels = ["Student ID", "First Name", "Last Name", "Age", "Email"]
entries = []

for i, label in enumerate(labels):
    tk.Label(
        form, text=label, font=("Arial", 10, "bold"),
        bg="#eef2f7"
    ).grid(row=0, column=i, padx=7, pady=5)

    entry = tk.Entry(form, font=("Arial", 11), width=17)
    entry.grid(row=1, column=i, padx=7, pady=5)
    entries.append(entry)

id_entry, first_entry, last_entry, age_entry, email_entry = entries

button_frame = tk.Frame(root, bg="#eef2f7", pady=12)
button_frame.pack()

buttons = [
    ("Add Student", add_student),
    ("View All", refresh),
    ("Search", search_student),
    ("Update", update_student),
    ("Delete", delete_student),
    ("Add Grade", add_grade),
    ("Average", average_grade),
    ("Clear", clear_fields),
]

for text, command in buttons:
    tk.Button(
        button_frame,
        text=text,
        command=command,
        font=("Arial", 10, "bold"),
        bg="#2563eb",
        fg="white",
        activebackground="#1d4ed8",
        activeforeground="white",
        width=12,
        pady=8,
        relief="flat",
        cursor="hand2"
    ).pack(side="left", padx=4)

table_frame = tk.Frame(root, padx=20, pady=15)
table_frame.pack(fill="both", expand=True)

columns = ("ID", "First Name", "Last Name", "Age", "Email", "Grade")

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=145, anchor="center")

table.pack(fill="both", expand=True)
table.bind("<<TreeviewSelect>>", select_student)

refresh()

root.mainloop()