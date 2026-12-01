#basic sy derived ,derived sy aik or drived ,last vali drived ki 2nd vali parent.

class car:    #fisrt class
    @staticmethod
    def start():
        print("car is started......")

    @staticmethod
    def stop():
        print("car stopped....")

class toyotacar(car):    #class car ki propertise inherit krni ha to brakets main car likha
    def __init__(self,brand):       #second class
        self.brand = brand

class forchunner(toyotacar):    #class toyotacar ki propertise inherit krni ha to brakets main toyotacar likha
    def __init__(self,type):    #third class
        self.type = type

car1 = forchunner("SUV")
car1.start()

