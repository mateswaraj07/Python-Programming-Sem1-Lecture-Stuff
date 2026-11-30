"""Implementation 3
Create a BankAccount class.
Requirements:
1. Create a constructor accepting account number, holder name and balance.
2. Make balance a private variable.
3. Create get_balance() to retrieve the balance.
4. Create set_balance() to update the balance.
5. Allow updates only if the balance is greater than or equal to zero.
6. Create an object and demonstrate both valid and invalid updates."""
class BankAccount:
    def __init__(self,ano,hname,bal):
        self.ano=ano
        self.hname=hname
        self.__bal=bal
    def get_bal(self):
        return self.__bal
    def set_bal(self,bal):
        if bal>=0:
            self.__bal=bal
        else:
            print("Invalid Balance!")
b=BankAccount(12345,"Swaraj",5000)
print("Initial Balance: ",b.get_bal())
b.set_bal(7000)
print("Updated Balance: ",b.get_bal())
b.set_bal(-3000)
print("Updated Balance: ",b.get_bal())