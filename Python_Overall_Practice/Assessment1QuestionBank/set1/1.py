"""1. Write a program that searches a number in a list and terminates the loop using break
once the number is found."""
l=[54,12,34,65,78,32,87,90]
key=int(input("Enter the number to search: "))
for i in range(len(l)):
    if l[i]==key:
        print(key," found at position ",i+1)
        break
else:
    print(key," is not present in the list")