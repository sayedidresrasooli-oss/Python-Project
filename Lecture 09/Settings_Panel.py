import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Settings Panel")
root.geometry("400x500")

# Variables
email = tk.BooleanVar(value=True)
sms = tk.BooleanVar()
desktop = tk.BooleanVar(value=True)
theme = tk.StringVar(value="Light")
volume = tk.IntVar(value=50)
language = tk.StringVar(value="English")

# Notifications
tk.Label(root, text="Notifications").pack()
tk.Checkbutton(root, text="Email", variable=email).pack()
tk.Checkbutton(root, text="SMS", variable=sms).pack()
tk.Checkbutton(root, text="Desktop", variable=desktop).pack()

# Theme
tk.Label(root, text="Theme").pack()
for t in ["Light", "Dark", "System"]:
    tk.Radiobutton(root, text=t, variable=theme,
                   value=t).pack()

# Volume
tk.Label(root, text="Notification Volume").pack()
tk.Scale(root, from_=0, to=100,
         variable=volume, orient="horizontal").pack()

# Language
tk.Label(root, text="Language").pack()
combo = ttk.Combobox(root, textvariable=language,
                     values=["English", "Dari", "Pashto"])
combo.pack()

# Summary
result = tk.Label(root, text="")
result.pack(pady=10)

def save():
    result.config(text=f"""
Email: {email.get()}
SMS: {sms.get()}
Desktop: {desktop.get()}
Theme: {theme.get()}
Volume: {volume.get()}
Language: {language.get()}
""")

def reset():
    email.set(False)
    sms.set(False)
    desktop.set(False)
    theme.set("Light")
    volume.set(50)
    language.set("English")
    result.config(text="")

# Buttons
tk.Button(root, text="Save", command=save).pack()
tk.Button(root, text="Reset", command=reset).pack()

root.mainloop()