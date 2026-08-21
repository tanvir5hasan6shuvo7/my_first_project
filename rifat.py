class Account :
    def __init__(self,bal,acc):
        self.balance = bal
        self.account_no = acc
    def debit(self,ammount):
        if(ammount > self.balance):
            print("Your don't have this ammount of money .")
            return
        self.balance -= ammount
        print("Tk.",ammount," is debited .","Your total ammount is ",self.balance,"Tk")

    def credit(self,ammount):
        self.balance += ammount
        print("Tk.",ammount," is credited .","Your total ammount is ",self.balance,"Tk")

    def net_balance(self):
        return self.balance

acc1 = Account(10000,12345)
acc1.credit(400)
acc1.debit(300)
acc1.debit(200000)
acc1.debit(200)
acc1.credit(180000)