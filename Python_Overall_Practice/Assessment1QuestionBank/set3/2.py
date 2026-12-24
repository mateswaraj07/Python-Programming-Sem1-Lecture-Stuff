"""2. Write a Python generator that yields the squares of numbers from 1 to 10"""
def squares():
    for i in range(1,11):
        yield i*i
for num in squares():
    print(num,end=" ")