import datetime
import random
from payment import calculate_payment
import asyncio
import threading
import time
#Q6
class InvalidPriceError(Exception):
    pass
#Q1
class Product:
    def __init__(self,pid,pname,price,qty):
        self.pid=pid
        self.pname=pname
        self.__price=price
        self.qty=qty
    #Q3
    def get_price(self):
        return self.__price
    def set_price(self,price):
        if price<=0:
            #print("Price cannot be Negative!")
            raise InvalidPriceError("Price cannot be NEGATIVE!")
        else:
            self.__price=price
    #Q4
    def calculate_total(self):
        total=self.__price*self.qty
        if total>5000:
            total=total-(total*0.10)
        return total
    def display_product(self):
        print(f"\nProduct ID: {self.pid}\nProduct Name: {self.pname}\nProduct Price:{self.get_price()}\nProduct Quantity: {self.qty}\nTotal: {self.calculate_total()}")

#Q5
class ShoppingCart:
    def __init__(self):
        self.products=[]
    def add_product(self,prod):
        self.products.append(prod)
    def display_products(self):
        for s in self.products:
            s.display_product()
    def calculate_bill(self):
        total=0
        for s in self.products:
            total+=s.calculate_total()
        return total

#Q7
class Order:
    def __init__(self,name):
        self.name=name
        self.order_id=random.randint(1000,9999)
        self.order_date=datetime.datetime.now().strftime("%d,%m,%Y")
    def display(self):
        print(f"\nName: {self.name}\nOrder ID: {self.order_id}\nOrder Date: {self.order_date}")

#Q9
class PreminumProduct(Product):
    def __init__(self, pid, pname, price, qty):
        super().__init__(pid, pname, price, qty)
    def calculate_total(self):
        total=self.get_price()*self.qty
        if total>5000:
            total-=(total*0.15)
        return total
    def display_product(self):
        return super().display_product()

#Q2
p1=Product(101,"Iphone18",150000,2)
p2=Product(102,"SamsungS24Ultra",80000,3)

s=ShoppingCart()
s.add_product(p1)
s.add_product(p2)

pp=PreminumProduct(101,"Iphone18ProMax",165000,2)
name=input("Enter your name: ")
o=Order(name)

p1.display_product()
p2.display_product()

try: 
    print("\nProduct ",p1.pid,": ",p1.get_price())
    p1.set_price(165000)
    print("\nAfter Update Product ",p1.pid,": ",p1.get_price())
    print("\nProduct ",p2.pid,": ",p2.get_price())
    p2.set_price(-90000)
    print("\nAfter Update Product ",p2.pid,": ",p2.get_price())
except InvalidPriceError as e:
    print("Error: ",e)

s.display_products()
print("Total Bill: ",s.calculate_bill())

o.display()

#Q8
amt=float(input("Enter amount: "))
print(f"Original Amt: {amt}\nFinal Payment Amt: {calculate_payment(amt)}")

pp.display_product()

#Q10
def generate_sales_report():
    print("Generating sales report...")
    time.sleep(3)
    print("Report Generated...")
t=threading.Thread(target=generate_sales_report)
t.start()
t.join()

async def fetch_sales_data():
    print("Fetching Sales Data...")
    await asyncio.sleep(2)
    print("Sales data fetched...")
#await fetch_sales_data()
asyncio.run(fetch_sales_data())