import tkinter as tk
from tkinter import messagebox
import sqlite3

# Database
con = sqlite3.connect("students.db")
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE,
    department TEXT,
    semester TEXT
)
""")
con.commit()

# Functions
def show():
    lst.delete(0, tk.END)
    cur.execute("SELECT * FROM students")
    for row in cur.fetchall():
        lst.insert(tk.END, row)

def add():
    if not name.get() or not email.get() or not dept.get() or not sem.get():
        messagebox.showerror("Error", "Fill all fields")
        return

    try:
        cur.execute("INSERT INTO students (name,email,department,semester) VALUES (?,?,?,?)",
                    (name.get(), email.get(), dept.get(), sem.get()))
        con.commit()
        show()
        clear()
    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Email already exists")

def select(event):
    if lst.curselection():
        row = lst.get(lst.curselection()[0])
        id_entry.delete(0, tk.END)
        id_entry.insert(0, row[0])
        name.delete(0, tk.END)
        name.insert(0, row[1])
        email.delete(0, tk.END)
        email.insert(0, row[2])
        dept.delete(0, tk.END)
        dept.insert(0, row[3])
        sem.delete(0, tk.END)
        sem.insert(0, row[4])

def update():
    if not id_entry.get():
        messagebox.showerror("Error", "Select a student")
        return
    try:
        cur.execute("UPDATE students SET name=?, email=?, department=?, semester=? WHERE id=?",
                    (name.get(), email.get(), dept.get(), sem.get(), id_entry.get()))
        con.commit()
        show()
        clear()
    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Email already exists")

def delete():
    if not id_entry.get():
        messagebox.showerror("Error", "Select a student")
        return
    if messagebox.askyesno("Confirm", "Delete this student?"):
        cur.execute("DELETE FROM students WHERE id=?", (id_entry.get(),))
        con.commit()
        show()
        clear()

def search():
    lst.delete(0, tk.END)
    cur.execute("SELECT * FROM students WHERE name LIKE ?", ('%' + name.get() + '%',))
    for row in cur.fetchall():
        lst.insert(tk.END, row)

def clear():
    id_entry.delete(0, tk.END)
    name.delete(0, tk.END)
    email.delete(0, tk.END)
    dept.delete(0, tk.END)
    sem.delete(0, tk.END)

# GUI
root = tk.Tk()
root.title("Student Management")
root.geometry("500x550")

tk.Label(root, text="Student ID").pack()
id_entry = tk.Entry(root)
id_entry.pack()

tk.Label(root, text="Name").pack()
name = tk.Entry(root)
name.pack()

tk.Label(root, text="Email").pack()
email = tk.Entry(root)
email.pack()

tk.Label(root, text="Department").pack()
dept = tk.Entry(root)
dept.pack()

tk.Label(root, text="Semester").pack()
sem = tk.Entry(root)
sem.pack()

tk.Button(root, text="Add Student", command=add).pack()
tk.Button(root, text="Update Student", command=update).pack()
tk.Button(root, text="Delete Student", command=delete).pack()
tk.Button(root, text="Search by Name", command=search).pack()
tk.Button(root, text="Show All", command=show).pack()
tk.Button(root, text="Clear", command=clear).pack()

lst = tk.Listbox(root, width=65)
lst.pack(pady=10)
lst.bind("<<ListboxSelect>>", select)

show()
root.mainloop()