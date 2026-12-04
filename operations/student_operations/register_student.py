from models.student import Student

def register_students(student_form, student_data):

    print("You are selected a student")

    noofstudent = int(input("Enter number of students: "))

    for i in range(noofstudent):
        print(f"\nEnter Student {i+1} Details")

        data = student_form()
        sdata = Student(data)
        student_data.append(sdata)

    print("\n========== STUDENT LIST ==========")

    for student in student_data:
        student.display_details()
        print(student.person_detail())
        print("----------------------")