import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Student Management System")
root.geometry("800x500")

# Heading
title_label = tk.Label(root, text="Student Management System", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

# Form Frame
form_frame = tk.Frame(root)
form_frame.pack(pady=10)

# Name
tk.Label(form_frame, text="Name").grid(row=0, column=0, padx=10, pady=5, sticky="w")
name_entry = tk.Entry(form_frame, width=30)
name_entry.grid(row=0, column=1, padx=10)

# Age
tk.Label(form_frame, text="Age").grid(row=1, column=0, padx=10, pady=5, sticky="w")
age_scale = tk.Scale(form_frame, from_=1, to=100, orient="horizontal")
age_scale.set(30)
age_scale.grid(row=1, column=1, padx=10)

# Course
tk.Label(form_frame, text="Course").grid(row=2, column=0, padx=10, pady=5, sticky="w")
course_entry = tk.Entry(form_frame, width=30)
course_entry.grid(row=2, column=1, padx=10)

# Gender
tk.Label(form_frame, text="Gender").grid(row=3, column=0, padx=10, pady=5, sticky="w")
gender_var = tk.StringVar(value="Male")

male_rb = tk.Radiobutton(form_frame, text="Male", variable=gender_var, value="Male")
female_rb = tk.Radiobutton(form_frame, text="Female", variable=gender_var, value="Female")
male_rb.grid(row=3, column=1, sticky="w")
female_rb.grid(row=3, column=1, padx=80, sticky="w")

# Student List
columns = ("details",)
tree = ttk.Treeview(root, columns=columns, show="headings", height=10)
tree.heading("details", text="Student Details")
tree.pack(fill="both", expand=True, padx=20, pady=10)

# Add Student Function
def add_student():
    name = name_entry.get().strip()
    age = age_scale.get()
    course = course_entry.get().strip()
    gender = gender_var.get()

    if not name or not course:
        messagebox.showwarning("Input Error", "Please fill all fields!")
        return

    student_text = f"{name} | Age: {age} | Course: {course} | Gender: {gender}"
    tree.insert("", "end", values=(student_text,))

    name_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)

# Delete Selected Function
def delete_selected():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showwarning("Selection Error", "Please select a student to delete!")
        return
    for item in selected_item:
        tree.delete(item)

# Buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

add_btn = tk.Button(btn_frame, text="Add Student", width=15, command=add_student)
add_btn.grid(row=0, column=0, padx=10)

delete_btn = tk.Button(btn_frame, text="Delete Selected", width=15, command=delete_selected)
delete_btn.grid(row=0, column=1, padx=10)

root.mainloop()
