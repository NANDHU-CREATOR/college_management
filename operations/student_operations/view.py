

def search_student(student_data):
    search_id = input("Enter Student ID: ")
    for student in student_data:
        if student.get_student_id() == search_id:
            print("\n Student Found!")
            student.display_details()
            return
    print("Student not found!")