#imporatnt and easy topic of inheritance
#when one class (childderived) derives the prperties & methods of another class(parent/base)

#propertise peachy vali sy inherit krna

#program
class car:
    colour = "black"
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
print(car1.colour)      #ye bahir ha is liyay brackets nai lagai