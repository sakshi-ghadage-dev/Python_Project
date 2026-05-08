import tkinter as tk
import csv


# Function to handle adding a new student or updating existing student
def add_student():
    student_name = entry_name.get()
    subject1 = float(entry_subject1.get())
    subject2 = float(entry_subject2.get())
    subject3 = float(entry_subject3.get())
    average = (subject1 + subject2 + subject3) / 3

    # Check if student already exists
    updated = False
    with open('student_data.csv', 'r', newline='') as file:
        reader = csv.reader(file)
        rows = list(reader)
        for i, row in enumerate(rows):
            if len(row)>=5 and row[0] == student_name:
                # Update existing student's grades
                rows[i][1] = str(subject1)
                rows[i][2] = str(subject2)
                rows[i][3] = str(subject3)
                rows[i][4] = str(average)
                updated = True
                break

    # If not updated, add as a new student
    if not updated:
        with open('student_data.csv', 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([student_name, subject1, subject2, subject3, average])
        display_message(f"Added {student_name} with an average of {average:.2f}")
    else:
        # Write updated data back to file
        with open('student_data.csv', 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(rows)
        display_message(f"Updated {student_name}'s grades with an average of {average:.2f}")


# Function to calculate and display average grades for all students
def calculate_averages():
    with open('student_data.csv', 'r', newline='') as file:
        reader = csv.reader(file)
        next(reader)  # Skip header if exists
        averages = []
        for row in reader:
            student_name = row[0]
            subject1 = float(row[1])
            subject2 = float(row[2])
            subject3 = float(row[3])
            average = (subject1 + subject2 + subject3) / 3
            averages.append(f"{student_name}: {average:.2f}")

        display_message("\n".join(averages))


# Function to display a message in the message label
def display_message(message):
    label_message.config(text=message)


# GUI Setup
root = tk.Tk()
root.title("Student Grade Calculator")

# Labels
label_name = tk.Label(root, text="Student Name:")
label_name.grid(row=0, column=0, padx=10, pady=10)
label_subject1 = tk.Label(root, text="Subject 1:")
label_subject1.grid(row=1, column=0, padx=10, pady=10)
label_subject2 = tk.Label(root, text="Subject 2:")
label_subject2.grid(row=2, column=0, padx=10, pady=10)
label_subject3 = tk.Label(root, text="Subject 3:")
label_subject3.grid(row=3, column=0, padx=10, pady=10)
label_message = tk.Label(root, text="")
label_message.grid(row=5, column=0, columnspan=2, padx=10, pady=10)

# Entry Widgets
entry_name = tk.Entry(root, width=30)
entry_name.grid(row=0, column=1, padx=10, pady=10)
entry_subject1 = tk.Entry(root, width=10)
entry_subject1.grid(row=1, column=1, padx=10, pady=10)
entry_subject2 = tk.Entry(root, width=10)
entry_subject2.grid(row=2, column=1, padx=10, pady=10)
entry_subject3 = tk.Entry(root, width=10)
entry_subject3.grid(row=3, column=1, padx=10, pady=10)

# Buttons
button_add_student = tk.Button(root, text="Add/Update Student", command=add_student)
button_add_student.grid(row=4, column=0, columnspan=2, padx=10, pady=10)
button_calculate = tk.Button(root, text="Calculate Averages", command=calculate_averages)
button_calculate.grid(row=6, column=0, columnspan=2, padx=10, pady=10)

# Start GUI main loop
root.mainloop()