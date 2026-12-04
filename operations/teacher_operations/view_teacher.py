def search_teacher(teacher_data):
    search_id = input("Enter Teacher ID: ")
    for teacher in teacher_data:
        if teacher.get_teacher_id() == search_id:
            print("\n Teacher Found!")
            teacher.display_details()
            return
    print(" Teacher not found!")