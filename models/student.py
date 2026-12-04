from models.person import Person

class Student(Person):

    def __init__(self , student_data):

        super().__init__(student_data)
        self.__student_id = student_data['student_id']  #private attribute


    def get_student_id(self):          #encapsulation
        return self.__student_id

    def set_student_id(self, new_id):  #updated version
        self.__student_id = new_id

    def update_name(self, new_name):
        self.name = new_name

    def display_details(self):
        print(f"Student Details: {self.__student_id}\n")
        print("Name: ", self.name)
        print("Age:", self.age)
        print("Email:", self.email)
        print("Student ID:", self.__student_id)  