"""1. Write a program to reverse an integer using arithmetic and a while loop. Example:
12340 should produce 4321."""
n=int(input("Enter a number: "))
rev=0
while n>0:
    digit=n%10
    rev=rev*10+digit
    n//=10
print("Reversed Integer: ",rev)