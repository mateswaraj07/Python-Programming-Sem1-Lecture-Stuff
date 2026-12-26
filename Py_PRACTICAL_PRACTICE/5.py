"""
Delegation + Container Class
These two concepts are related.
1. Container class
A container class stores multiple objects.
Example: A Library stores multiple Book objects.
class Book:
    def __init__(self, name):
        self.name = name
class Library:
    def __init__(self):
        self.books = []
    def add_book(self, book):
        self.books.append(book)
    def display(self):
        for b in self.books:
            print(b.name)
b1 = Book("Python")
b2 = Book("Java")
lib = Library()
lib.add_book(b1)
lib.add_book(b2)
lib.display()
Output:
Python
Java
2. Delegation
Delegation means one class gives responsibility to another class to perform a task.
Example: A Customer has an Account. The Customer delegates deposit and withdrawal operations to the Account.
class Account:
    def deposit(self, amount):
        print("Deposited:", amount)
class Customer:
    def __init__(self):
        self.account = Account()
    def deposit(self, amount):
        self.account.deposit(amount)
c = Customer()
c.deposit(5000)
Remember:
- Container = Stores multiple objects.
- Delegation = One object uses another object's methods to perform work.
"""
"""
Create a Book and Library system.
1. Create a Book class with title and author.
2. Create a Library class.
3. Store multiple Book objects inside a list.
4. Create add_book() to add books.
5. Create display_books() to display all books.
6. Create two Book objects and add them to the Library.
"""
class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
class Library:
    def __init__(self):
        self.books=[]
    def add_book(self,book):
        self.books.append(book)
    def display_books(self):
        for book in self.books:
            print(book.title," ",book.author)
b1=Book("ABC","XYZ")
b2=Book("PQR","LMN")
l=Library()
l.add_book(b1)
l.add_book(b2)
l.display_books()