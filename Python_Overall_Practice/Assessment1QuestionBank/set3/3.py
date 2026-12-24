"""3. Write a program to display numbers from 1 to 30 excluding multiples of 7 using
continue"""
for i in range(1,31):
    if i % 7 == 0:
        continue
    print(i, end=" ")