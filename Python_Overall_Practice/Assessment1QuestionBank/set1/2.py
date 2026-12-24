"""Write a program that counts the number of digits in a positive integer without
converting it into a string. For example, input 58321 should produce 5."""
n=int(input("Enter a number: "))
count=0
while n>0:
    digit=n%10
    count+=1
    n//=10
print("Number of digits in are: ",count)