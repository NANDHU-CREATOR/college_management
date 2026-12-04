
def update_teacher(teacher_data):

    teacher_id = input("Enter Teacher ID: ")

    for teacher in teacher_data:

        if teacher.get_teacher_id() == teacher_id:

            print("\nTeacher Found!")
            teacher.display_details()

            print("\nWhat do you want to update?")
            print("1. Name")
            print("2. Age")
            print("3. Email")
            print("4. Subject")
            print("5. Teacher ID")

            choice = input("Enter your choice: ")

            if choice == "1":
                new_name = input("Enter new name: ")
                teacher.update_name(new_name)

            elif choice == "2":
                new_age = int(input("Enter new age: "))
                teacher.age = new_age

            elif choice == "3":
                new_email = input("Enter new email: ")
                teacher.email = new_email

            elif choice == "4":
                new_subject = input("Enter new Subject: ")
                teacher.set_subject(new_subject)

            elif choice == "5":
                new_id = input("Enter new Teacher ID: ")
                teacher.set_teacher_id(new_id)

            else:
                print("Invalid choice!")
                return

            print("\nTeacher Updated Successfully!")
            teacher.display_details()
            return

    print("Teacher Not Found!")
