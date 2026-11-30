"""Implementation 9B
Practice – Operator Overloading
Scenario: Shopping Cart
Create a Product class.
Requirements:
1. Constructor accepts product name and price.
2. Implement __add__().
3. When two Product objects are added, return the sum of their prices.
4. Create two Product objects.
5. Add them using the + operator."""
class Product:
    def __init__(self,name,price):
        self.name=name
        self.price=price
    def __add__(self, other):
        return self.price+other.price
    def display(self):
        print(f"\nProduct Name: {self.name}\nPrice: {self.price}")
p1=Product("Pen",10)
p2=Product("Pencil",5)
p1.display()
p2.display()
p3=p1+p2
print("p1+p2: ",p3)