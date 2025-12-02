import pyodbc
print("pyodbc is installed and working")

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=DESKTOP-3L987GS\\SQLEXPRESS;"
    "Trusted_Connection=yes;"
    "Encrypt=no;"
    "TrustServerCertificate=yes;"
)

cursor = conn.cursor()
print("Connected to SQL Server Successfully")

cursor.execute("""
IF OBJECT_ID('students','U') IS NULL
CREATE TABLE students(
id INT IDENTITY(1,1) PRIMARY KEY,
name NVARCHAR(50),
age INT,
grade NVARCHAR(10)
);              
""")
conn.commit()
print("Table 'students' checked created successfully!")


import tkinter as tk
from tkinter import messagebox

# Main Window
root = tk.Tk()
root.title("Student Management System")
root.geometry("350x350")

# Labels and Entries

tk.Label(root, text="Name:", font=("Arial", 12)).place(x=30, y=30)
name_entry = tk.Entry(root, width=25)
name_entry.place(x=120, y=30)

tk.Label(root, text="Age:", font=("Arial", 12)).place(x=30, y=70)
age_entry = tk.Entry(root, width=25)
age_entry.place(x=120, y=70)

tk.Label(root, text="Grade:", font=("Arial", 12)).place(x=30, y=110)
grade_entry = tk.Entry(root, width=25)
grade_entry.place(x=120, y=110)

# Button Functions

def add_student():
    name = name_entry.get()
    age = age_entry.get()
    grade = grade_entry.get()

    if name == "" or age == "" or grade == "":
        messagebox.showerror("Error", "All fields are required!")
    else:
        messagebox.showinfo("Success", f"Student '{name}' added!")

def view_students():
    messagebox.showinfo("View Students", "This will show student list.")

def update_student():
    messagebox.showinfo("Update", "This will update student details.")

def delete_student():
    messagebox.showinfo("Delete", "This will delete student.")

# Buttons

tk.Button(root, text="Add Student", width=20, command=add_student).place(x=90, y=160)
tk.Button(root, text="View Student", width=20, command=view_students).place(x=90, y=200)
tk.Button(root, text="Update Student", width=20, command=update_student).place(x=90, y=240)
tk.Button(root, text="Delete Student", width=20, command=delete_student).place(x=90, y=280)

root.mainloop()

