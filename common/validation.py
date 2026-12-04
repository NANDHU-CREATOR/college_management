def get_email(email_list):
    while True:
        email = input("Enter Email: ")
        if email in email_list:
            print("email already exist!! enter another email.")
        elif "@" in email and "." in email and " " not in email:
            email_list.append(email)
            return email
        else:
            print("\033[1;31mInvalid email address!\033[0m")


            

def get_phone_number(phone_list):
    while True:
        phone_number = input("Enter phone number: ")
        if phone_number in phone_list:
            print("phone number alredy exist! enter another  number.")
        elif phone_number.isdigit() and len(phone_number) == 10:
            phone_list.append(phone_number)
            return phone_number
        else:
            print("\033[1mInvalid phone number! Enter exactly 10 digits.\033[0m")
