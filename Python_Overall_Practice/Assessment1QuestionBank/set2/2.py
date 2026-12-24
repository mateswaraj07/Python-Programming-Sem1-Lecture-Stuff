"""2. Create a generator that produces all odd numbers between 11 and 20."""
def odd_numbers():
    for i in range(11,21):
        if i%2!=0:
            yield i
for num in odd_numbers():
    print(num, end=" ")