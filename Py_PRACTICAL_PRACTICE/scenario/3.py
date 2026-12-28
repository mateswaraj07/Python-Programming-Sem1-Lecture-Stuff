"""
# **Case Study 2: Library Book Management System**
20 Marks
Moderate Difficulty
**Problem Statement:**
Create a Library Book Management System with the following requirements.
### **Q1. Class and Constructor (4 Marks)**
1. Create a `Book` class with book ID, title, author and price.
2. Use a constructor to initialize all attributes.
3. Create a `display()` method to display book details.
### **Q2. Functions (4 Marks)**
1. Create a function `calculate_total(*args)` that accepts multiple book prices and returns their total.
2. Create another function `book_details(**kwargs)` to display additional book information.
### **Q3. Module (4 Marks)**
1. Create a module named `book_utils.py`.
2. Import the `datetime` module inside it.
3. Create a function `current_date()` that returns the current date.
4. Create a function `discount(price)` that returns the price after a 10% discount.
### **Q4. Regular Expressions (4 Marks)**
Use the `re` module to validate:
1. Book ID (format: `BK` followed by 4 digits).
2. Email address.
3. ISBN number (13 digits only).
### **Q5. Exception Handling (4 Marks)**
1. Raise `ValueError` if book price is less than or equal to zero.
2. Raise `ValueError` if the book ID is invalid.
3. Handle exceptions using `try-except`.
4. Display appropriate error messages.
## **Your instructions**
- Write two separate files: `main.py` and `book_utils.py`.
- Use simple Python code.
- Don't skip any requirement.
"""
import book_utils as bu
import re
# Q1. Class and Constructor
class Book:
    # Initialize attributes
    def __init__(self, id, title, author, price):
        self.id = id
        self.title = title
        self.author = author
        self.price = price
    # Display book details
    def display(self):
        print(self.id, self.title, self.author, self.price)
# Q2. Functions
# Accept multiple prices and calculate total
def calculate_total(*args):
    total = sum(args)
    return total
# Accept additional details using **kwargs
def book_details(**kwargs):
    print(kwargs)
# Q3. Module
print("Current Date:", bu.current_date())
price = 1000
print("Price after 10% discount:", bu.discount(price))
# Q4. Regular Expressions
# 1. Book ID validation
book_id = "BK1234"
if re.fullmatch(r'BK[0-9]{4}', book_id):
    print("Valid Book ID")
else:
    print("Invalid Book ID")
# 2. Email validation
email = "library@gmail.com"
if re.fullmatch(r'.+@.+\..+', email):
    print("Valid Email")
else:
    print("Invalid Email")
# 3. ISBN validation
isbn = "9781234567890"
if re.fullmatch(r'[0-9]{13}', isbn):
    print("Valid ISBN")
else:
    print("Invalid ISBN")
# Q5. Exception Handling
try:
    id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    price = float(input("Enter Book Price: "))
    # Validate Book ID
    if not re.fullmatch(r'BK[0-9]{4}', id):
        raise ValueError("Invalid Book ID")
    # Validate Book Price
    if price <= 0:
        raise ValueError("Book price must be greater than zero")
    # Create object
    b = Book(id, title, author, price)
    print("\nBook Details:")
    b.display()
except ValueError as e:
    print("Error:", e)