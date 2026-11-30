"""Implementation 4
Create a Product class for a shopping system.
Requirements:
1. Constructor should accept:
   - Product ID
   - Product Name
   - Price
   - Quantity
2. Create a method called calculate_total().
3. Calculate:
   Total = Price × Quantity
4. If the total is greater than ₹5,000, give a 10% discount.
5. Return the final amount."""
class Product:
    def __init__(self,pid,pname,price,qty):
        self.pid=pid
        self.pname=pname
        self.price=price
        self.qty=qty
    def calulate_total(self):
        total=self.price*self.qty
        if total>5000:
            return (total-(total*10)/100)
        else:
            return total
    def show_product(self):
        print(f"\nProduct id: {self.pid}\nProduct Name: {self.pname}\nProduct Price: {self.price}\nProduct Quantity: {self.qty}")
p1=Product(101,"Laptop",50000,2)
p2=Product(102,"Pencil",10,5)
p1.show_product()
print("Total: ",p1.calulate_total())
p2.show_product()
print("Total: ",p2.calulate_total())