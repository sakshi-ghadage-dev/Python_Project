import tkinter as tk
from tkinter import messagebox

class StudentGradeApp:
    def __init__(self,master):
        self.master=master
        self.master.title("Student Grade Calculator")

        self.label_name=tk.Label(master,text="Student Name:")
        self.label_name.grid(row=0,column=0,padx=10,pady=10)

        self.label_grade=tk.Label(master,text="Grade:")
        self.label_grade.grid(row=1,column=0,padx=10,pady=10)

        self.entry_name=tk.Entry(master)
        self.entry_name.grid(row=0,column=1,padx=10,pady=10)

        self.entry_grade=tk.Entry(master)
        self.entry_grade.grid(row=1,column=0,padx=10,pady=10)

        self.button_add=tk.Button(master,text="Add Student",command=self.add_student)
        self.button_add.grid(row=2,column=0,columnspan=2,padx=10,pady=10)

        self.button_update=tk.Button(master,text="Update Grade",command=self.update_grade)
        self.button_update.grid(row=3,column=0,columnspan=2,padx=10,pady=10)

        self.button_average=tk.Button(master,text="Calculate average",command=self.calculate_average)
        self.button_average.grid(row=4,column=0,columnspan=2,padx=10,pady=10)

        self.text_output=tk.Text(master,height=10,width=40)
        self.text_output.grid(row=5,column=0,columnspan=2,padx=10,pady=10)


    def add_student(self):
        name=self.entry_name.get()
        grade=self.entry_grade.get()

        if name and grade:
            try:
                grade=float(grade)
                with open("student_grades.txt","a")as file:
                    file.write(f"{name},{grade}\n")
                messagebox.showinfo("Success",f"Added {name} with grade {grade} successfully!")
                self.entry_name.delete(0,tk.END)
                self.entry_grade.delete(0,tk.END)
            except ValueError:
                messagebox.showerror("Error","Grade must be a number!")

        else:
            messagebox.showerror("Error","Please enter both name and grade!")


    def update_grade(self):
        name=self.entry_name.get()
        grade=self.entry_grade.get()

        if name and grade:
            try:
                grade=float(grade)
                updated=False
                with open("student_grades.txt","r+")as file:
                    lines=file.readlines()
                    file.seek(0)
                    for line in lines:
                        if name in line:
                            file.write(f"{name},{grade}\n")
                            updated=True
                        else:
                            file.write(line)
                        file.truncate()
                    if updated:
                        messagebox.showinfo("Success", f"Updated {name}'s grade to {grade}!")
                    else:
                        messagebox.showerror("Error",f"{name} not found!")
                        self.entry_name.delete(0,tk.END)
                        self.entry_grade.delete(0,tk.END)
            except ValueError:
                messagebox.showerror("Error","Grade must be a number!")
        else:
            messagebox.showerror("Error","Please enter both name and grade!")

    def calculate_average(self):
        try:
            with open("student_grades.txt","r")as file:
                lines=file.readlines()
                if not lines:
                    messagebox("Warning","No student data found!")
                    return
                    total_students=len(lines)
                    total_grade=0

                    for line in lines:
                        garde_str=line.strip().split(',')
                        total_grade+=float(grade_str)
                        average_grade=total_garde/total_students
                        self.text_output.delete(1.0,tk.END)

                        self.text_output.insert(tk.END,f"Total  students:{total_studentd}\n")
                        self.text_output.insert(tk.END,f"Average grade:{average_grade:2f}\n")
        except FileNotFounderror:
            messagebox.showerror("Error","Student data file not found!")
        except ZeroDivisionerror:
            messagebox.showerror("Error","No student data available to calculate average!")


#main function
def main():
    root=tk.Tk()
    app=StudentGradeApp(root)
    root.mainloop()

if __name__=="__main__":
    main()

