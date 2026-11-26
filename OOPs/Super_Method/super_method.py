#super method is used to call the parent class method from the child class
class car:
    def __init__(self, type):
        self.type = type

    @staticmethod
    def start():
        print("car is started......")

    @staticmethod
    def stop():
        print("car stopped....")

class toyotacar(car):
    def __init__(self,name,type):
        self.name = name
        super().__init__(type)
        super().start()

car1 = toyotacar("prius","electric")
print(car1.type)

