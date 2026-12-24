"""1. Write a function that accepts any number of numeric arguments and returns their
average. If no numbers are provided, it should return 0."""
def average(*args):
    if len(args)==0:
        return 0
    sum=0
    n=len(args)
    for i in range(n):
        sum+=args[i]
    return (sum/n)
print("Average: ",average(3,2,1,4,5))