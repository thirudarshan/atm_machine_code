class atm:
    def welcome(self):
        print("welcome plss insert your card....... ")
class check_balance:
    def __init__(self,balance=100000):
        self.balance=balance
    def check(self):
        print(self.balance)
class withdrawl(check_balance):
    def wi(self,withdrawl_amount):
        self.withdrawl_amount=withdrawl_amount
        if amount2<self.withdrawl_amount:
            print(self.balance-self.withdrawl_amount)
        else:
            print("insufficient balance")
class deposit(check_balance):
    def dep(self,deposit_amount):
        self.deposit_amount=deposit_amount
        print(self.balance+self.deposit_amount)
a=atm()
a.welcome()
print("1.checking_balance   2.deposit_amount   3.withdrawl_amount   4.Exit")
while True:
    choice=int(input("Enter the choice(1/2/3/4):"))
    if choice == 1:
        c=check_balance()
        c.check()
    elif choice==2:
        amount1=int(input("Enter the deposit_amount:"))
        d=deposit()
        d.dep(amount1)
    elif choice==3:
        amount2=int(input("Enter the withdrawl_amount:"))
        w=withdrawl()
        w.wi(amount2)
    elif choice==4:
        break
    else:
        print("Invalid choice:")
