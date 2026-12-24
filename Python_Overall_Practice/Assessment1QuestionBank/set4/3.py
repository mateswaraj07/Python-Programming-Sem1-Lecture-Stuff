"""3. Write a program to display numbers from 1 to 20 excluding multiples of 4 using
continue"""
for i in range(1,21):
    if i % 4 == 0:
        continue
    print(i, end=" ")