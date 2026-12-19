# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit 3 | Q3.1
class BankAccount:
    total_accounts=0
    interest_rate=4.0
    def __init__(self, number, balance=0):
        if not self.validate(number): raise ValueError("Invalid account number")
        self._account_no=number
        self.__balance=float(balance)
        self.history=[]
        BankAccount.total_accounts+=1
    @staticmethod
    def validate(number): return str(number).isalnum() and len(str(number))>=4
    @classmethod
    def update_rate(cls, rate): cls.interest_rate=rate
    def deposit(self, amount):
        if amount<=0: print("Amount must be positive"); return
        self.__balance+=amount; self.history.append(("Deposit",amount))
    def withdraw(self, amount):
        if amount<=0 or amount>self.__balance: print("Insufficient balance/invalid amount"); return
        self.__balance-=amount; self.history.append(("Withdraw",amount))
    def transfer(self, other, amount):
        if amount>0 and amount<=self.__balance:
            self.withdraw(amount); other.deposit(amount); self.history.append(("Transfer to",other._account_no))
        else: print("Transfer failed")
    def show(self):
        print(self._account_no,"Balance:",self.__balance,"Interest rate:",self.interest_rate,"%")
        print("History:",self.history)
accounts={}
while True:
    print("\n1 Create 2 Deposit 3 Withdraw 4 Transfer 5 Show 6 Update interest 0 Exit")
    ch=input("Choice: ")
    if ch=="0": break
    if ch=="1":
        no=input("Account number: ")
        try: accounts[no]=BankAccount(no,float(input("Opening balance: ")))
        except ValueError as e: print(e)
    elif ch in ("2","3"):
        no=input("Account number: "); acc=accounts.get(no)
        if not acc: print("Account not found"); continue
        amt=float(input("Amount: "))
        acc.deposit(amt) if ch=="2" else acc.withdraw(amt)
    elif ch=="4":
        a=accounts.get(input("From: ")); b=accounts.get(input("To: "))
        if a and b: a.transfer(b,float(input("Amount: ")))
        else: print("Account not found")
    elif ch=="5":
        for a in accounts.values(): a.show()
        print("Total accounts:",BankAccount.total_accounts)
    elif ch=="6": BankAccount.update_rate(float(input("New rate: ")))
