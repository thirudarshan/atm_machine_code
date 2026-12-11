class payment:
    def pay(self):
        pass
class upi(payment):
    def __init__(self,upi_amount):
        self.upi_amount=upi_amount
        
    def pay(self):
        print("Amount=",(self.upi_amount-(self.upi_amount*0.1)))
class cod(payment):
    def __init__(self,cod_amount):
        self.cod_amount=cod_amount
    def pay(self):
        print("Amount=",(self.cod_amount+100))

print("1.upi payment    2.cod payment")
a=int(input("enter the choice(1/2):"))
b=int(input("enter the amount:"))
if a==1:
    u=upi(b)
    u.pay()
elif a==2:
    c=cod(b)
    c.pay()
else:
    print("invalid choice")