file_object = open("Result.txt", "a")
# write a data in a file
file_object.write("\nAppending the line to this file.\n")
file_object.close()


#Function to read student data from file=:
def read_student_data(file_name):
    student_data= []
    with open(file_name,'r')as file:
        for line in file:
            parts=line.strip().split(",")
            name=parts[0]
            grades=list(map(int,parts[1:]))  #Convert grades from string to int.
            student_data.append((name,grades))
            return student_data

#Function to calculate average grades for a student=:
def calculate_average_grades(grades):
    if not grades:
        return 0.0
    return sum(grades)/len(grades)

#Function to write student data to file=:
def write_student_data(file_name,student_data):
    with open(file_name,'w')as file:
        for name,grades in student_data:
            grade_str=",".join(map(str,grades))
            file.write(f"{name},{grade_str}\n")

#Function to add a new student=:
def add_student(filename,name,grades):
    with open(file_name,'a')as file:
        grade_str=','.join(map(str,grades))
        file.write(f"{name},{grade_str}\n")

#Function to update grades for an existing student=:
def update_grades(file_name,name,new_grades):
    student_data=read_student_data(file_name)
    updated=False
    for i,(student_name,grades)in enumerate(student_data):
        if student_data==name:
            student_data[i]=(name,new_grades)
            update=True
            break
        if updated:
            write_student_data(file_name,student_data)
            print(f"Grades Updated for{name}.")
        else:
            print(f"Student {name} not found.")

#Function to display all student data=:
def display_student_data(file_name):
    student_data = read_student_data(file_name)
    for name, grades in student_data:
        average_grade=calculate_average_grades(grades)
        print(f"Name:{name},Grades:{grades},Average Grade{average_grade}")

#Example Usage=:
file_name='Result.txt'

#Display all student data=:
print("Student Grades=:")
display_student_data(file_name)

'''#Add a new student=:
new_name="Tejashri"
new_grades=[80,75,82]
add_student(file_name,new_name,new_grades)
print(f"\nAdded new student:{new_name}")'''

#Update grades for an existing student=:
existing_name="Sakshi"
new_grades=[90,92,95]
update_grades(file_name,existing_name,new_grades)

#Display all student data again=:
print("\n Updated Student Grades=:")
display_student_data(file_name)