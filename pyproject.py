
#read data from a file
def read_data(filename):
    students=[]
    try:
        with open(filename,'r')as file:
            for line in file:
                line=line.strip().split(',')
                name=line[0]
                grades=list(map(int,line[1:]))
                students.append({'name':name,'grades':grades})
    except FileNotFoundError:
        print(f"Error:{filename}not found.")
    return students


#Calculate average grades
def calculate_average(grades):
    if len(grades)==0:
        return 0
    return sum(grades)/len(grades)


#Display student data
def display_students(students):
    for student in  students:
        avg_grade=calculate_average(student['grades'])
        print(f"{student['name']}: Grades {student['grades']}, Average Grade: {avg_grade:.2f}")


#Main Application Logic
def main():
    filename= 'students.txt'
    students= read_data(filename)

    while True:
        print("\nOptions:")
        print("1. Display all students")
        print("2. Add a new student")
        print("3. Update grades for a student")
        print("4. Quit")

        choice=input("Enter your choice (1-4):")

        if choice == '1':
            display_students(students)

        elif choice == '2':
            name=input("Enter the name of the new student: ")
            grades_str= input("Enter the grades separated by commas:")
            grades=list(map(int,grades_str.split(',')))
            students.append({'name':name,'grades':grades})
            print("Student added successfully.")

        elif choice == '3':
            name = input("Enter the name of the student whose grades you want to update:")
            found=False
            for student in students:
                if student['name'] == name:
                    grades_str = input("Enter the new grades separated by commas: ")
                    grades= list(map(int,grades_str.split(',')))
                    student['grades'] = grades
                    print("Grades updated successfully.")
                    found = True
                    break
            if not found:
                print(f"Student '{name}' not found.")

        elif choice == '4':
            print("Saving data and quitting.")
            with open(filename, 'w') as file:
                for student in students:
                    grade_str = ','.join(map(str, student['grades']))
                    file.write(f"{student['name']},{grade_str}\n")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 4.")



if __name__ == "__main__":
    main()

