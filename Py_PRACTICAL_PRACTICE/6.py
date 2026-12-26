"""
Exception Handling: Exception handling helps us handle errors without abruptly stopping the program.
Remember these four keywords:
- try – Put code that may cause an error.
- except – Handle the error.
- else – Runs if no error occurs.
- finally – Always runs.
Example:
try:
    a = int(input("Enter a number: "))
    print(10 / a)
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Enter numbers only")
finally:
    print("Program completed")
"""
"""
Write a program that:
1. Takes two numbers from the user.
2. Divides the first number by the second.
3. Handles ZeroDivisionError.
4. Handles ValueError.
5. Displays "Program completed" using finally.
"""
try:
    n1=int(input("Enter first Number: "))
    n2=int(input("Enter second Number: "))
    q=n1/n2
except ZeroDivisionError as e:
    print("Error ",e)
except ValueError as e:
    print("Error: ",e)
else:
    print("Quotient: ",q)
finally:
    print("Thank you for dividing with us!")