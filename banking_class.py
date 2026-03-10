class bankaccount:
    def __init__(self,acc_name,id):
        self.acc_name=acc_name
        self.id=id
        self.__balance=0 #da private dy 
    def deposit(self,amount):
        if amount > 0:
            self.__balance += amount
            print(f"deposited :{amount}")
        else:
            print("deposited amount must be postive dude")

    def withdraw(self,amount):
        if 0 < amount < self.__balance:
            self.__balance-=amount
            print(f"withdraw : {amount}")
        else:
            print("insuffenct balance")
    def getbalance(self):
        return self.__balance
    def show_Data(self):
        return f"account holder name : {self.acc_name}\naccount id : {self.id}"
    
if__name__="__main__"
acc=bankaccount("jawad ali","98756373")
print(acc.show_Data())
acc.deposit(100)
acc.withdraw(50)
print(f"your current account balance is :{acc.getbalance()}")
acc.withdraw(30)

print(f"your current account balance is :{acc.getbalance()}")
