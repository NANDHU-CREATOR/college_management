class Person:
    def __init__(self, personData):
        self.name = personData['name']
        self.age = personData['age']
        self.email = personData['email'] 
        self.phone = personData['phone_no'] 
        self.address = personData['address'] 

    def person_detail(self):
        return (
            f"Personal Information\n"
            f"Name: {self.name}\n"
            f"Email: {self.email}\n"
            f"Phone: {self.phone}\n"
            f"Address: {self.address}"
        )
        


