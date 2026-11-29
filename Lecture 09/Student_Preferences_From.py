import tkinter as tk
from tkinter import ttk, messagebox


def submit():
    name = name_var.get().strip()
    dept = dept_var.get()
    skills = [skills_lb.get(i) for i in skills_lb.curselection()]

    # اعتبارسنجی (Validation)
    if not name or not dept or not skills:
        messagebox.showerror("Error", "Please enter name, select a department, and choose at least one skill!")
        return

    comms = [c for c, v in [("Email", email_var.get()), ("SMS", sms_var.get())] if v]

    # نمایش خلاصه ساختاریافته (Structured Summary)
    summary = (
        f"Name: {name}\n"
        f"Department: {dept}\n"
        f"Study Mode: {mode_var.get()}\n"
        f"Communication: {', '.join(comms) if comms else 'None'}\n"
        f"Experience Level: {exp_scale.get()}/10\n"
        f"Skills: {', '.join(skills)}"
    )
    messagebox.showinfo("Student Preferences Summary", summary)


root = tk.Tk()
root.title("Student Preferences Form")
root.geometry("350x470")

# ۱. بخش اطلاعات شخصی (LabelFrame اول)
f1 = ttk.LabelFrame(root, text="Basic Info", padding=10)
f1.pack(fill="x", padx=10, pady=5)

ttk.Label(f1, text="Student Name:").pack(anchor="w")
name_var = tk.StringVar()
ttk.Entry(f1, textvariable=name_var).pack(fill="x", pady=2)

ttk.Label(f1, text="Department:").pack(anchor="w")
dept_var = tk.StringVar()
ttk.Combobox(f1, textvariable=dept_var, values=["Computer Science", "Software Eng", "IT"], state="readonly").pack(
    fill="x", pady=2)

# ۲. بخش ترجیحات و مهارت‌ها (LabelFrame دوم)
f2 = ttk.LabelFrame(root, text="Preferences & Skills", padding=10)
f2.pack(fill="x", padx=10, pady=5)

ttk.Label(f2, text="Study Mode:").pack(anchor="w")
mode_var = tk.StringVar(value="On-Campus")
for m in ["On-Campus", "Online"]:
    ttk.Radiobutton(f2, text=m, variable=mode_var, value=m).pack(anchor="w")

ttk.Label(f2, text="Communication:").pack(anchor="w", pady=(5, 0))
email_var, sms_var = tk.BooleanVar(), tk.BooleanVar()
ttk.Checkbutton(f2, text="Email", variable=email_var).pack(anchor="w")
ttk.Checkbutton(f2, text="SMS", variable=sms_var).pack(anchor="w")

ttk.Label(f2, text="Programming Experience (1-10):").pack(anchor="w", pady=(5, 0))
exp_scale = tk.Scale(f2, from_=1, to=10, orient="horizontal")
exp_scale.pack(fill="x")

ttk.Label(f2, text="Skills (Select multiple):").pack(anchor="w", pady=(5, 0))
skills_lb = tk.Listbox(f2, selectmode="multiple", height=4)
for s in ["Python", "Java", "C++", "HTML/CSS"]:
    skills_lb.insert(tk.END, s)
skills_lb.pack(fill="x")

# دکمه ثبت
ttk.Button(root, text="Submit", command=submit).pack(pady=10)

root.mainloop()