#koi object b create krty hain code k andr vo memory k andr jaga leti ha 
#agr hum ne koi na use hony vali object  create kr di to vo hu individually delete kr skty hain
#use to delete obect properties and also itself.

# class student:
#     def __init__(self,name):
#         self.name = name

# s1= student("shardahh")

# print(s1.name)
# del s1.name
# print(s1.name)  #public qke ye class k bahir ha



#program to show public and private attributes
# class account:
#     def __init__(self,account_no,account_pass):
#         self.account_no = account_no        #public
#         self.__account_pass = account_pass   #account sy pahly do slaces lagany sy ye private ho gya or ab koi class k bahir is ko access nai kr skta
    
#     def rest_pass(self):
#         print(self.__account_pass) #ye chaly ga ku k class k anderha

# s1 = account(1234,"abcd")
# print(s1.account_no)
# print(s1.__account_pass) # nhi chaly ga ku k class k bahir ha 
# print(s1.reset_pass())



#for hide
class person:
    __name = "Tahreem"      #hide

    def __hello(self):           #hide
        print("hello")

    def welcome(self):
        self.__hello()

p1 = person()

print(p1.welcome())

#hide ki hui public attributes k thorough acces ni ho skti
#private attributes & methods are meant to be used only within the class and are not 
#accessible from outside the class.

