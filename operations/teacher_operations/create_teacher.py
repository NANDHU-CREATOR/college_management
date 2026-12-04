from common.subjects import single_subject
from common.validation import get_email, get_phone_number
import common.data as data


def teacher_form():
   

    name = input("Enter name: ")
    age = int(input("Enter age: "))
    email = get_email(data.teacher_emails)
    subject = single_subject()
    phone_no = get_phone_number(data.teacher_phone)
    address = input("Enter Address:")


    teacher_id = f"rit_t{data.teacher_counter}"
    data.teacher_counter += 1 

    teacher_details = {
        "name" : name,
        "age" : age,
        "email" : email,
        "subject" : subject,
        "phone_no" : phone_no,
        "address" : address,
        "teacher_id": teacher_id

    }
    return teacher_details