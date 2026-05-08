import tkinter as tk
from tkinter import messagebox
#Initialize Tkinter
root=tk.Tk()
root.title("Student Grade Calculator")

# Labels and Entry fields
label_name = tk.Label(root, text="Student Name:")
entry_name = tk.Entry(root)

label_mark1 = tk.Label(root, text="Subject 1 Mark:")
entry_mark1 = tk.Entry(root)

label_mark2 = tk.Label(root, text="Subject 2 Mark:")
entry_mark2 = tk.Entry(root)

label_mark3 = tk.Label(root, text="Subject 3 Mark:")
entry_mark3 = tk.Entry(root)

#Text widget for displaying output
text_output=tk.Text(root,height=10,width=40)
def read_students():
    try:
        with open('students.txt', 'r') as file:
            students_data = file.readlines()
        return students_data
    except FileNotFoundError:
        return []


def write_student(name, marks):
    with open('students.txt', 'a') as file:
        file.write(f"{name},{marks[0]},{marks[1]},{marks[2]}\n")


def update_student(name, new_marks):
    students_data = read_students()
    updated_data = []
    updated = False

    for student in students_data:
        parts = student.strip().split(',')
        if len(parts) >= 4 and parts[0] == name:
            updated_data.append(f"{name},{new_marks[0]},{new_marks[1]},{new_marks[2]}\n")
            updated = True
        else:
            updated_data.append(student)

    if updated:
        with open('students.txt', 'w') as file:
            file.writelines(updated_data)
        return True
    else:
        return False


def calculate_average_marks():
    students_data = read_students()

    if not students_data:
        return "No students found."

    total_subjects = 3
    total_students = len(students_data)
    total_marks = [0] * total_subjects

    for student in students_data:
        parts = student.strip().split(',')
        if len(parts) >= 4:
            try:
                for i in range(total_subjects):
                    total_marks[i] += float(parts[i + 1])
            except ValueError:
                continue

    average_message = ""
    for i in range(total_subjects):
        average_mark = total_marks[i] / total_students
        average_message += f"Average Mark for Subject {i + 1}: {average_mark:.2f}\n"

    return average_message


def add_student():
    name = entry_name.get()
    mark1 = entry_mark1.get()
    mark2 = entry_mark2.get()
    mark3 = entry_mark3.get()

    if name and mark1 and mark2 and mark3:
        try:
            marks = [float(mark1), float(mark2), float(mark3)]
            write_student(name, marks)
            messagebox.showinfo("Success", "Student added successfully!")
            entry_name.delete(0, tk.END)
            entry_mark1.delete(0, tk.END)
            entry_mark2.delete(0, tk.END)
            entry_mark3.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Marks must be numbers.")
    else:
        messagebox.showerror("Error", "Please enter all fields.")


def update_marks():
    name = entry_name.get()
    mark1 = entry_mark1.get()
    mark2 = entry_mark2.get()
    mark3 = entry_mark3.get()

    if name and mark1 and mark2 and mark3:
        try:
            new_marks = [float(mark1), float(mark2), float(mark3)]
            if update_student(name, new_marks):
                messagebox.showinfo("Success", f"Marks updated for {name}!")
                entry_name.delete(0, tk.END)
                entry_mark1.delete(0, tk.END)
                entry_mark2.delete(0, tk.END)
                entry_mark3.delete(0, tk.END)
            else:
                messagebox.showerror("Error", f"Student {name} not found.")
        except ValueError:
            messagebox.showerror("Error", "Marks must be numbers.")
    else:
        messagebox.showerror("Error", "Please enter all fields.")


def display_average_marks():
    average_message = calculate_average_marks()
    text_output.delete(1.0, tk.END)
    text_output.insert(tk.END, average_message)

# Labels and Entry fields
'''label_name = tk.Label(root, text="Student Name:")
entry_name = tk.Entry(root)

label_mark1 = tk.Label(root, text="Subject 1 Mark:")
entry_mark1 = tk.Entry(root)

label_mark2 = tk.Label(root, text="Subject 2 Mark:")
entry_mark2 = tk.Entry(root)

label_mark3 = tk.Label(root, text="Subject 3 Mark:")
entry_mark3 = tk.Entry(root)'''

# Layout widgets
label_name.grid(row=0, column=0, padx=10, pady=10)
entry_name.grid(row=0, column=1, padx=10, pady=10)

label_mark1.grid(row=1, column=0, padx=10, pady=10)
entry_mark1.grid(row=1, column=1, padx=10, pady=10)

label_mark2.grid(row=2, column=0, padx=10, pady=10)
entry_mark2.grid(row=2, column=1, padx=10, pady=10)

label_mark3.grid(row=3, column=0, padx=10, pady=10)
entry_mark3.grid(row=3, column=1, padx=10, pady=10)

button_add = tk.Button(root, text="Add Student", command=add_student)
button_update = tk.Button(root, text="Update Marks", command=update_marks)
button_average = tk.Button(root, text="Calculate Average", command=display_average_marks)

button_add.grid(row=4, column=0, columnspan=2, pady=10)
button_update.grid(row=5, column=0, columnspan=2, pady=10)
button_average.grid(row=6, column=0, columnspan=2, pady=10)

text_output.grid(row=7, column=0, columnspan=2, padx=10, pady=10)

root.mainloop()