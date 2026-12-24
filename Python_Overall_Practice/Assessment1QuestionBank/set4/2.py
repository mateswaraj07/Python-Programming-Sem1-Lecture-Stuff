"""2. Write a Python generator function to generate even numbers up to a specified limit"""
def even_numbers(limit):
    for i in range(1,limit+1):
        if i % 2 == 0:
            yield i

n=int(input("Enter Limit: "))
for num in even_numbers(n):
    print(num,end=" ")