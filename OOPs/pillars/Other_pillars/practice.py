#create acount class with 2 attributes balance & account no.create method for debit,credit &printing the balance

class account:
    def __init__(self,balance,accountno):
        self.balance= balance
        self.accountno= accountno

    #debit method
    def debit(self,amount):
        self.balance-=amount
        print("Rs",amount,"was dubited")
        print("total balance=",self.get_balance())

    #credit method
    def credit(self,amount):
        self.balance+=amount
        print("Rs",amount,"was credited ")
        print("total balance=",self.get_balance())

    #printing balance
    def get_balance(self):
        return self.balance
        
    
acc1 = account(10000,12345)
print(acc1.balance)
print(acc1.accountno)
acc1.debit(1000)
acc1.credit(500)
acc1.credit(40000)
acc1.debit(10000)