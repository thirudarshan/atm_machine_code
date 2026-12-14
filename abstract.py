from abc import ABC, abstractmethod
class bank(ABC):
    @abstractmethod
    def check(self):
        pass
    @abstractmethod
    def wi(self):
        pass
    @abstractmethod
    def dep(self):
       pass
class sbi(bank):
    def __init__(self,balance):
        self.balance=balance
    def check(self):
        print("Available Balance:",self.balance)
    def wi(self, withdrawl_amount):
        self.withdrawl_amount=withdrawl_amount
        if amount2<self.balance:
            self.balance=self.balance-self.withdrawl_amount
            print("Remaining Balance:",self.balance)
        else:
            print("insufficient balance")
    def dep(self,deposit_amount):
        self.deposit_amount=deposit_amount
        self.balance=self.balance+self.deposit_amount
        print("Available Balance:",self.balance)
b=int(input("Enter Initial balance:"))
print("-----Welcome To SBI BANK-----")
s=sbi(b)
print("1.checking_balance   2.deposit_amount   3.withdrawl_amount   4.Exit")
while True:
    choice=int(input("Enter the choice(1/2/3/4):"))
    if choice == 1:
        s.check()
    elif choice==2:
        amount1=int(input("Enter the deposit_amount:"))
        s.dep(amount1)
    elif choice==3:
        amount2=int(input("Enter the withdrawl_amount:"))
        s.wi(amount2)
    elif choice==4:
        break
    else:
        print("Invalid choice:")
print("thank you for choosing SBI BANK...")
