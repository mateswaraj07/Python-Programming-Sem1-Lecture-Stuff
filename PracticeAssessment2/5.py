"""Implementation 5
Create a simple Shopping Cart System.
Class 1: Product
Constructor:
- Product ID
- Product Name
- Price
Method:
- display() – Display product information.
Class 2: ShoppingCart
Constructor:
- Create an empty list called products.
Methods:
1. add_product(product) – Add a Product object to the list.
2. display_cart() – Display all products using their display() method.
3. calculate_bill() – Calculate and return the total price of all products."""
class Product:
    def __init__(self,pid,pname,price):
        self.pid=pid
        self.pname=pname
        self.price=price
    def display(self):
        print(f"\nProduct ID: {self.pid}\nProduct Name: {self.pname}\nProduct Price: {self.price}")
class ShoppingCart:
    def __init__(self):
        self.products=[]
    def add_product(self,product):
        self.products.append(product)
    def display_cart(self):
        for s in self.products:
            s.display()
    def calculate_bill(self):
        total=0
        for s in self.products:
            total+=s.price
        return total
p1=Product(101,"Laptop",50000)
p2=Product(102,"Pencil",10)
s=ShoppingCart()
s.add_product(p1)
s.add_product(p2)
s.display_cart()
print("\nTotal: ",s.calculate_bill())