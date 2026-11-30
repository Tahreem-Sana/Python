#basic sy derived single parent and singke child
class car:    #fisrt class
    @staticmethod
    def start():
        print("car iis started......")

    @staticmethod
    def stop():
        print("car stopped....")

class toyotacar(car):    #class car ki propertise inherit krni ha to brakets main car likha
    def __init__(self,name):
        self.name = name

car1 = toyotacar("forchunner")
car2 = toyotacar("prius")

print(car1.name)
print(car2.name)
print(car1.start())    #kun k start def valy k ander ha is liyay bracket () main aana
print(car1.colour)

#ye single inheritance ka example ha ku k is main aik child class ha aur aik parent class ha