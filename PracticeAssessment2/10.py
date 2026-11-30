"""Implementation task - 10
Scenario: Bank Account
Create a class BankAccount.
Requirements:
1. Constructor accepts account holder name and balance.
2. Create a custom exception called InsufficientBalanceError.
3. Create a method withdraw(amount).
4. If withdrawal amount is greater than balance, raise your custom exception.
5. Otherwise, deduct the amount and display the remaining balance.
6. Handle the exception using try-except."""
class InsufficientBalanceError(Exception):
    pass
class BankAccount:
    def __init__(self,hname,bal):
        self.hname=hname
        self.bal=bal
    def withdraw(self,amt):
        try:
            if amt>self.bal:
                raise InsufficientBalanceError("Insufficient Funds!")
        except InsufficientBalanceError as e:
            print("Error: ",e)
        else:
            self.bal-=amt
            print("Updated balance: ",self.bal)
a=BankAccount("Swaraj",100000)
a.withdraw(50000)
a.withdraw(100000) #gives error