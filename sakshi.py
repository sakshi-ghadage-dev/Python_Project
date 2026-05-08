import tkinter as tk
from tkinter import messagebox

# Initialize Tkinter
root = tk.Tk()
root.title("Student Grade Calculator")

# Labels and Entry fields
label_name = tk.Label(root, text="Student Name:")
entry_name = tk.Entry(root)

label_grade1 = tk.Label(root, text="Grade1:")
entry_grade1 = tk.Entry(root)

label_grade2 = tk.Label(root, text="Grade2:")
entry_grade2 = tk.Entry(root)

label_grade3 = tk.Label(root, text="Grade3:")
entry_grade3 = tk.Entry(root)

# Text widget for displaying output
text_output = tk.Text(root, height=10, width=40)


def read_students():
    try:
        with open('students.txt', 'r') as file:
            students_data = file.readlines()
        return students_data
    except FileNotFoundError:
        return []


def write_student(name, grade1,grade2,grade3):
    with open('students.txt', 'a') as file:
        file.write(f"{name},{grade1},{grade2},{grade3}\n")


def update_student(name, new_grade1,new_grade2,new_grade3):
    students_data = read_students()
    updated_data = []
    updated = False

    for student in students_data:
        parts = student.strip().split(',')
        if len(parts) == 2 and parts[0] == name:
            updated_data.append(f"{name},{new_grade1},{new_grade2},{new_grade3}\n")
            updated = True
        else:
            updated_data.append(student)

    if updated:
        with open('students.txt', 'w') as file:
            file.writelines(updated_data)
        return True
    else:
        return False


def calculate_average_grade(grade1,grade2,grade3):
    students_data = read_students()

    if not students_data:
        return "No students found."

    total_grades = 0
    num_students = 0

    for student in students_data:
        parts = student.strip().split(',')
        if len(parts) == 2:
            try:
                #grade = float(parts[1][2][3])
                total_grades =entry_grade1+entry_grade2+entry_grade3
                num_students += 1
            except ValueError:
                continue

    if num_students > 0:
        average_grade = total_grades / num_students
        return f"Average Grade: {average_grade:.2f}"
    else:
        return "No valid grades found."


def add_student():
    name = entry_name.get()
    grade1 = entry_grade1.get()
    grade2 = entry_grade2.get()
    grade3 = entry_grade3.get()

    if name and grade1 and grade2 and grade3:
        try:
            grade1 = float(grade1)
            grade2 = float(grade2)
            grade3 = float(grade3)
            write_student(name, grade1,grade2,grade3)
            messagebox.showinfo("Success", "Student added successfully!")
            entry_name.delete(0, tk.END)
            entry_grade1.delete(0, tk.END)
            entry_grade2.delete(0, tk.END)
            entry_grade3.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Grade must be a number.")
    else:
        messagebox.showerror("Error", "Please enter both name and grade.")


def update_grade():
    name = entry_name.get()
    new_grade1 = entry_grade1.get()
    new_grade2 = entry_grade2.get()
    new_grade3 = entry_grade3.get()


    if name and new_grade1 and new_grade2 and new_grade3:
        try:
            new_grade = float(new_grade1,new_grade2,new_grade3)
            if update_student(name, new_grade):
                messagebox.showinfo("Success", f"Grade updated for {name}!")
                entry_name.delete(0, tk.END)
                entry_grade1.delete(0, tk.END)
                entry_grade2.delete(0, tk.END)
                entry_grade3.delete(0, tk.END)
            else:
                messagebox.showerror("Error", f"Student {name} not found.")
        except ValueError:
            messagebox.showerror("Error", "Grade must be a number.")
    else:
        messagebox.showerror("Error", "Please enter both name and new grade.")


def display_average():
    average_message = calculate_average_grade(entry_grade1,entry_grade2,entry_grade3)
    text_output.delete(1.0, tk.END)
    text_output.insert(tk.END, average_message)

# Layout widgets
label_name.grid(row=0, column=0, padx=10, pady=10)
entry_name.grid(row=0, column=1, padx=10, pady=10)
label_grade1.grid(row=1, column=0, padx=10, pady=10)
entry_grade1.grid(row=1, column=1, padx=10, pady=10)
label_grade2.grid(row=2, column=0, padx=10, pady=10)
entry_grade2.grid(row=2, column=1, padx=10, pady=10)
label_grade3.grid(row=3, column=0, padx=10, pady=10)
entry_grade3.grid(row=3, column=1, padx=10, pady=10)




button_add = tk.Button(root, text="Add Student", command=add_student)
button_update = tk.Button(root, text="Update Grade", command=update_grade)
button_average = tk.Button(root, text="Calculate Average", command=display_average)

button_add.grid(row=4, column=0, columnspan=2, pady=10)
button_update.grid(row=5, column=0, columnspan=2, pady=10)
button_average.grid(row=6, column=0, columnspan=2, pady=10)

text_output.grid(row=7, column=0, columnspan=2, padx=10, pady=10)

root.mainloop()