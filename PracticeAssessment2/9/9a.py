"""Implementation 9A
Create the following two files.
File 1: calculator.py
Create a class called Calculator with:
- add(a,b)
- subtract(a,b)
- multiply(a,b)
- divide(a,b)
File 2: main.py
1. Import Calculator from calculator.py.
2. Create an object.
3. Perform all four operations.
4. Display the results."""
from calc import Calculator
c=Calculator(2,5)
print("Addition: ",c.add())
print("Subtraction: ",c.sub())
print("Multiplication: ",c.mul())
print("Division: ",c.div())