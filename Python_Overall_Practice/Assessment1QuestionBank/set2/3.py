"""3. Write a program to display numbers from 1 to 20 excluding multiples of 5 using
continue"""
for i in range(1,21):
    if i % 5 == 0:
        continue
    print(i, end=" ")