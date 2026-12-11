class BankAccount:
    def __init__(self, name: str, account_number: int, balance: float, transactions: list = None):
        self.name = name
        self.__accountNumber = account_number
        self.__balance = balance
        self.transactions = transactions if transactions is not None else []
    def show_details(self):
        print(self.name)
        print(self.__accountNumber)
        print(self.__balance)

    def deposit(self,amount):
        self.__balance+=amount
        self.transactions.append(f"deposited: {amount}")


    def withdraw(self,amount):
        if(amount<=self.__balance):
          self.__balance-=amount
          self.transactions.append(f"withdraw : {amount}" )
        else:
            print("insufficient Balance")

    def check_balance(self):
        print(f"Balance : {self.__balance}")

    def transaction_history(self):
        return self.transactions;

a1 = BankAccount("Yash", 1001, 5000)
a2 = BankAccount("Rahul", 1002, 10000)

a1.show_details()

a1.deposit(2000)
a1.withdraw(1500)
a1.withdraw(10000)

print(a1.check_balance())
print(a2.check_balance())

print(a1.transaction_history())



