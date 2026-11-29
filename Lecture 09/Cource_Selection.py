import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Course Selection")
root.geometry("400x450")

# Courses
courses = [
    "Python", "Java", "C++", "JavaScript",
    "HTML", "CSS", "Database", "Networking",
    "Operating System", "Data Structures",
    "Software Engineering", "Computer Graphics"
]

# Listbox with Scrollbar
frame = tk.Frame(root)
frame.pack(pady=10)

scroll = tk.Scrollbar(frame)
scroll.pack(side="right", fill="y")

lst = tk.Listbox(frame, selectmode="multiple",
                 height=8, yscrollcommand=scroll.set)
lst.pack(side="left")

scroll.config(command=lst.yview)

for course in courses:
    lst.insert(tk.END, course)

# Semester
tk.Label(root, text="Select Semester").pack()

semester = ttk.Combobox(root,
    values=["Semester 1", "Semester 2",
            "Semester 3", "Semester 4"])
semester.pack(pady=5)
semester.current(0)

# Selected count
count = tk.Label(root, text="Selected: 0")
count.pack()

def update(event):
    count.config(text=f"Selected: {len(lst.curselection())}")

lst.bind("<<ListboxSelect>>", update)

# Show selection
def show():
    selected = [lst.get(i) for i in lst.curselection()]
    result.config(text=f"Courses: {', '.join(selected)}\n"
                       f"Semester: {semester.get()}")

# Clear selection
def clear():
    lst.selection_clear(0, tk.END)
    result.config(text="")
    update(None)

tk.Button(root, text="Show Selection", command=show).pack(pady=5)
tk.Button(root, text="Clear Selection", command=clear).pack()

result = tk.Label(root, text="", wraplength=350)
result.pack(pady=15)

root.mainloop()