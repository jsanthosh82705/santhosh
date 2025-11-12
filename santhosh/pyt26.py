class bankaccount:
    balance=0
    def withdraw(self,amount):
        self.balance-=amount
        return self.balance
    def deposit(self,amount):
        self.balance+=amount
        return self.balance
    def balancecheck(self):
        print("\n new balance is rs.{}".format(self.balance))
    def bal_return(self):
        return(self.balance)
BT=bankaccount()

while True:
    print("1.deposit")
    print("2.withdraw")
    print("3.balance")
    print("4.exit")
    ch=int(input("enter your choise:"))
    if ch==1:
        while True:
            amount=int(input("enter amount to deposit:"))
            if amount>0:
                BT.deposit(amount)
                break
            else:
                print("enter valid amount")
                continue
    if ch==2:
        while True:
            amount=int(input("enter amount to withdraw:"))
            if BT.bal_return()>amount:
                BT.withdraw(amount)
                break
            else:
                BT.balancecheck()
                print("\n low balance,enter leser amount")
                continue
    if ch==3:
        BT.balancecheck()
    if ch==4:
        break
    
