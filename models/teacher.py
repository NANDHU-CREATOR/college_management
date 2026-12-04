from models.person import Person

class Teacher(Person):

    def __init__(self, teacher_data):

        super().__init__(teacher_data)
        self.subject = teacher_data["subject"]
        self.__teacher_id = teacher_data["teacher_id"]
    def get_teacher_id(self):
        return self.__teacher_id      #getter method 
    
        
    def display_details(self):
        print(f"Teacher Details: {self.__teacher_id}\n")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Email:", self.email)
        print("Subject:", self.subject)
        print("phone_number:", self.phone)
        print("Address:", self.address)
     