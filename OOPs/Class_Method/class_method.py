class person:
    name = "John"

    def changeName(self,name):  
        self.__class__.name="ravi"  # class attribute change
        self.name = name

    @classmethod
    def changeName(cls, name):
        cls.name = name  # class attribute change 

p1 = person()
p1.changeName("Mike")
print(p1.name)  # Output: Mike
print(person.name)  
