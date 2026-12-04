#polymorphisms 
from models.teacher import Teacher
from models.student import Student

from operations.student_operations.register_student import register_students
from operations.student_operations.create_student import student_form
from operations.student_operations.view import search_student
from operations.student_operations.update_student import update_student

from operations.teacher_operations.create_teacher import teacher_form
from operations.teacher_operations.register_teacher import register_teachers
from operations.teacher_operations.view_teacher import search_teacher
from operations.teacher_operations.update_teacher import update_teacher

from common.subjects import multiple_subjects,single_subject
from common.validation import get_email, get_phone_number
import common.data as data

student_data =data.student_data
teacher_data = data.teacher_data

print("========= college management system ==========")
while True:
    print("\n1. Register Student")
    print("2. Register Teacher")
    print("3. Search Student")
    print("4. Search Teacher")
    print("5. Update Student")
    print("6. Update Teacher")
    print("7. Exit")


    choice = int(input("Enter a choice: "))
    if choice == 1:
        register_students(student_form, student_data)

    elif choice == 2:
        register_teachers(teacher_form, teacher_data)
       
    elif choice == 3:
        search_student(student_data)

    elif choice == 4:   
        search_teacher(teacher_data)    
    elif choice == 5:
        update_student(student_data)

    elif choice == 6:
        update_teacher(teacher_data)

    elif choice == 7:
        print("Thank You")
        break
    else:
        print("Invalid choice") 


