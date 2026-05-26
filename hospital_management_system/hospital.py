from tkinter import *
from tkinter import messagebox
import sqlite3

# Database Connection
conn = sqlite3.connect('hospital.db')
cursor = conn.cursor()

# Create Table
cursor.execute('''
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age TEXT,
    disease TEXT,
    doctor TEXT,
    fees INTEGER,
    total_bill INTEGER
)
''')

conn.commit()

# Main Window
root = Tk()
root.title("Hospital Management System")
root.geometry("600x600")
root.config(bg="lightblue")

# Heading
Label(root, text="Hospital Management System", font=("Arial", 20, "bold"), bg="lightblue").pack(pady=10)

# Variables
name_var = StringVar()
age_var = StringVar()
disease_var = StringVar()
doctor_var = StringVar()
fees_var = StringVar()

# Function to Calculate Bill

def calculate_bill():
    try:
        fees = int(fees_var.get())
        total = fees + 500
        return total
    except:
        return 0

# Function to Save Data

def save_data():
    name = name_var.get()
    age = age_var.get()
    disease = disease_var.get()
    doctor = doctor_var.get()
    fees = fees_var.get()

    if name == "" or age == "" or disease == "" or doctor == "" or fees == "":
        messagebox.showerror("Error", "All fields are required")
        return

    total_bill = calculate_bill()

    cursor.execute('''
    INSERT INTO patients(name, age, disease, doctor, fees, total_bill)
    VALUES (?, ?, ?, ?, ?, ?)
    ''', (name, age, disease, doctor, fees, total_bill))

    conn.commit()

    messagebox.showinfo("Success", f"Record Saved\nTotal Bill: ₹{total_bill}")

    clear_fields()

# Function to Clear Fields

def clear_fields():
    name_var.set("")
    age_var.set("")
    disease_var.set("")
    doctor_var.set("")
    fees_var.set("")

# Labels and Entries

Label(root, text="Patient Name", bg="lightblue", font=("Arial", 12)).pack()
Entry(root, textvariable=name_var, width=40).pack(pady=5)

Label(root, text="Age", bg="lightblue", font=("Arial", 12)).pack()
Entry(root, textvariable=age_var, width=40).pack(pady=5)

Label(root, text="Disease", bg="lightblue", font=("Arial", 12)).pack()
Entry(root, textvariable=disease_var, width=40).pack(pady=5)

Label(root, text="Doctor Name", bg="lightblue", font=("Arial", 12)).pack()
Entry(root, textvariable=doctor_var, width=40).pack(pady=5)

Label(root, text="Doctor Fees", bg="lightblue", font=("Arial", 12)).pack()
Entry(root, textvariable=fees_var, width=40).pack(pady=5)

# Buttons
Button(root, text="Save Record", command=save_data, bg="green", fg="white", width=20).pack(pady=10)

Button(root, text="Exit", command=root.destroy, bg="red", fg="white", width=20).pack(pady=5)

root.mainloop()

conn.close()
