from models.teacher import Teacher

def register_teachers(teacher_form, teacher_data):

    print("you are selected a teacher")
    noofteacher = int(input("Enter number of teacher: "))

    for i in range(noofteacher):
        print(f"\nEnter Teacher {i+1} Details")
        data = teacher_form()
        tdata = Teacher(data)
        teacher_data.append(tdata)

    print("\n========== TEACHER LIST ==========")

    for teacher in teacher_data:
        teacher.display_details()
        print(teacher.person_detail())
        print("----------------------")