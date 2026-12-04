subject_list = [
    "Python",
    "Java",
    "C",
    "C++",
    "Data Structures",
    "Database Management System",
    "Computer Networks",
    "Operating System",
    "Artificial Intelligence",
    "Machine Learning",
    "Web Development"
]


# Function 1: Single subject selection
def single_subject():

    print("\nAvailable Subjects:")

    for i, subject_name in enumerate(subject_list, start=1):
        print(i, subject_name)

    choice = int(input("Select one subject number: "))

    return subject_list[choice - 1]


# Function 2: Multiple subject selection
def multiple_subjects():

    print("\nAvailable Subjects:")

    for i, subject_name in enumerate(subject_list, start=1):
        print(i, subject_name)

    choices = input("Select multiple subjects (example: 1,2,3): ")

    selected_subjects = []

    for choice in choices.split(","):
        subject = subject_list[int(choice.strip()) - 1]
        selected_subjects.append(subject)

    return selected_subjects