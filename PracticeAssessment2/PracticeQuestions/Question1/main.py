import random
import datetime
import threading
import time
import asyncio
#Q1
class Book:
    def __init__(self,book_id,book_name,author,price):
        self.book_id=book_id
        self.book_name=book_name
        self.author=author
        self.price=price
    def display(self):
        print(f"\nBook ID: {self.book_id}\nBook Name: {self.book_name}\nAuthor: {self.author}\nPrice: {self.price}")
#Q3
class Student:
    def __init__(self,student_id,student_name,fine_amt):
        self.student_id=student_id
        self.student_name=student_name
        self.__fine_amt=fine_amt
    def get_fine_amt(self):
        return self.__fine_amt
    def set_fine_amt(self,new_fine_amt):
        if new_fine_amt<0:
            print("Fine amount cannot be less than zero!")
        else:
            self.__fine_amt=new_fine_amt
    def display(self):
        print(f"\nStudent ID:{self.student_id}\nStudent Name: {self.student_name}\nFine: {self.get_fine_amt()}")

#Q4
class LibraryBook:
    def __init__(self,bname,price,days_late):
        self.bname=bname
        self.price=price
        self.days_late=days_late
    def calculate_fine(self):
        if self.days_late==0:
            fine=0
        elif self.days_late<=5:
            fine=self.days_late*5
        else:
            fine=(5*5)+(self.days_late-5)*10
        print(f"\nBook Name: {self.bname}\nFine: {fine}")

#Q5
class Library:
    def __init__(self):
        self.books=[]
    def add_book(self,book):
        self.books.append(book)
    def display_all_books(self):
        for s in self.books:
            s.display()
    def total_books(self):
        return f"Total Books: {len(self.books)}"

#Q6
class InvalidBookPriceError(Exception):
    pass
class Book1:
    def __init__(self,book_name,price):
        self.book_name=book_name
        self.price=price
        if self.price<=0:
            raise InvalidBookPriceError("Price must be greater than zero")
    #Q9
    def __add__(self, other):
        return self.price+other.price
    def display(self):
        print(f"\nBook Name: {self.book_name}\nPrice: {self.price}")

#Q7
class LibraryMember:
    library_name="IMCC KRC"
    def __init__(self,name):
        self.name=name
        self.member_id=random.randint(1000,9999)
        self.reg_date=datetime.datetime.now()
    def display(self):
        print(f"\nStudent Name: {self.name}\nMember ID: {self.member_id}\nRegistration Date: {self.reg_date.strftime("%d-%M-%Y")}\nLibrary: {self.library_name}")
    @classmethod
    def change_library_name(cls,newname):
        cls.library_name=newname

#Q8
class LibraryMember1:
    def __init__(self,name,books_issued):
        self.name=name
        self.books_issued=books_issued
    def calculate_limit(self):
        return 2
class PreminumMember(LibraryMember1):
    def __init__(self, name, books_issued):
        super().__init__(name, books_issued)
    def calculate_limit(self):
        return 5



#Q2
b1=Book(101,"Chhava","Shivaji Sawant",500)
b2=Book(102,"Sambhaji","Vishwas Patil",700)
b1.display()
b2.display()

s1=Student(1,"Swaraj",200)
s1.display()
s1.set_fine_amt(-900)
s1.display()

lb1=LibraryBook("Aesoph Fables",200,3)
lb2=LibraryBook("Sinbad the Sailor",300,8)
lb1.calculate_fine()
lb2.calculate_fine()

l=Library()
l.add_book(b1)
l.add_book(b2)
l.display_all_books()
print(l.total_books())

try:
    book_name=input("Enter Book Name: ")
    price=float(input("Enter Book Price: "))
    book1=Book1(book_name,price)
    book1.display()
except InvalidBookPriceError as e:
    print("Error: ",e)

name=input("Enter your Name: ")
lm=LibraryMember(name)
lm.display()
LibraryMember.change_library_name("IMCC Knowledge Resource Center")
lm.display()

m1=LibraryMember1("Swaraj",1)
m2=PreminumMember("Pranav",3)
print(f"Member 1: {m1.name} Maximum Issue Limit: {m1.calculate_limit()}")
print(f"Member 2: {m2.name} Maximum Issue Limit: {m2.calculate_limit()}")

#Q9
try:
    book_name=input("Enter Book Name: ")
    price=float(input("Enter Book Price: "))
    book1=Book1(book_name,price)
    book_name1=input("Enter Book Name: ")
    price1=float(input("Enter Book Price: "))
    book2=Book1(book_name1,price1)
    book1.display()
    book2.display()
    book3=book1+book2
    print(book3)
except InvalidBookPriceError as e:
    print("Error: ",e)

#Q10
def generate_report():
    print("Generating Report...")
    time.sleep(3)
    print("Report Generated...")
def send_notification():
    print("Sending Notification...")
    time.sleep(2)
    print("Notification sent...")
t1=threading.Thread(target=generate_report)
t2=threading.Thread(target=send_notification)
t1.start()
t2.start()
t1.join()
t2.join()
async def fetch_library_data():
    print("Fetching Library Data...")
    await asyncio.sleep(2)
    print("Library data fetched...")
async def main():
    await asyncio.gather(
        fetch_library_data()
    )
asyncio.run(main())