import sqlite3

# 1. Create database
con = sqlite3.connect("university.db")
cur = con.cursor()

# 2. Create students table
cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    semester INTEGER
)
""")

# 3. Insert five students using parameterized queries
students = [
    (1, "Ali", "Computer Science", 1),
    (2, "Ahmad", "IT", 2),
    (3, "Sara", "Software Engineering", 3),
    (4, "Omar", "IT", 2),
    (5, "Zahra", "Computer Science", 4)
]

cur.executemany(
    "INSERT INTO students VALUES (?, ?, ?, ?)",
    students
)

# 4. Display all records
print("All Students:")
cur.execute("SELECT * FROM students")
print(cur.fetchall())

# 5. Search by semester
print("Students in Semester 2:")
cur.execute("SELECT * FROM students WHERE semester = ?", (2,))
print(cur.fetchall())

# 6. Update one student's department
cur.execute(
    "UPDATE students SET department = ? WHERE id = ?",
    ("IT", 1)
)

# 7. Delete one record by ID
cur.execute("DELETE FROM students WHERE id = ?", (5,))

# 8. Print final table contents
print("Final Table:")
cur.execute("SELECT * FROM students")
print(cur.fetchall())

# Save and close
con.commit()
con.close()