balance=100000
def check():
    global balance
    return balance
def deposit(dep):
    global balance
    balance=balance+dep
    return balance
def withdrawl_amount(withdrawl):
    global balance
    if balance >= withdrawl:
        balance= balance-withdrawl
        print(balance)
    else:
        print("insufficient balance")
print("1.checking_balance   2.deposit_amount   3.withdrawl_amount   4.Exit")
while True:
    choice=int(input("Enter the choice(1/2/3/4):"))
    if choice == 1:
        print(check())
    elif choice==2:
        de=int(input("Enter the deposit_amount:"))
        d=deposit(de)
        print("balance=",d)
    elif choice==3:
        wi=int(input("Enter the withdrawl_amount:"))
        withdrawl_amount(wi)
    elif choice==4:
        break
    else:
        print("Invalid choice:")