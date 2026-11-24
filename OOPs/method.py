#method to say hello and welcome students

class student:
    clg_name = "ABC College"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def welcome(self):
        print("welcome student",self.name)

    def get_marks(self):
        return self.get_marks


s1 = student("tahreem",19)
s1.welcome()
print(s1.get_marks())


