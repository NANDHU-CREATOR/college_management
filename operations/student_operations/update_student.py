def update_student(student_data):
    student_id = input("Enter student_id: ")

    for student in student_data:
        if student.get_student_id() == student_id:
            print("\n Student Found!")
            student.display_details()

            print("\nWhat do you want to update?")
            print("1. Name")
            print("2. Age")
            print("3. Email")
            print("4. Student ID")

            choice = input("Enter your choice: ")

            if choice == "1":
                new_name = input("Enter new name: ")
                student.update_name(new_name)

            elif choice == "2":
                new_age = int(input("Enter new age: "))
                student.age = new_age

            elif choice == "3":
                new_email = input("Enter new email: ")
                student.email = new_email

            elif choice == "4":
                new_id = input("Enter new Student ID: ")
                student.set_student_id(new_id)

            else:
                print("Invalid choice!")
                return

            print("\nStudent Updated Successfully!")
            student.display_details()
            return

    print("Student Not Found!")