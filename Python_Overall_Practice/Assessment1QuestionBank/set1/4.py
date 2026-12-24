"""4. Create a generator that produces all even numbers between 1 and 30."""
def even_numbers():
    for i in range(1,31):
        if i%2==0:
            yield i
for num in even_numbers():
    print(num,end=" ")