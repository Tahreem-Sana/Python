#abstraction means abstract ka mtlb hita ha chupa hua jo clear nai ha 
#(hiding the implementation ,user ko only important cheezyn deakhana)
#only show essential things to user

#program
class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.cluch = False

    def start(self):
        self.acc = True
        self.cluch = True
        print("car started")

car1 = Car()
car1.start()

