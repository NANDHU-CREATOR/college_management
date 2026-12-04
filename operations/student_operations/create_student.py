from common.subjects import multiple_subjects
from common.validation import get_email, get_phone_number
import common.data as data


def student_form():
   

    name = input("Enter name: ")
    age = int(input("Enter age: "))
    email = get_email(data.student_emails)    
    subject = multiple_subjects()
    phone_no = get_phone_number(data.student_phone)
    address = input("Enter Address:")

    student_id = f"rit_{data.student_counter}"
    data.student_counter += 1

    student_details = {
        "name": name,
        "age": age,
        "email": email,
        "student_id": student_id,
        "subject": subject,
        "phone_no": phone_no,
        "address": address
    }

    return student_details