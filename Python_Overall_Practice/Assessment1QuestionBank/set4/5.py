"""5. Write a function that accepts any number of numeric arguments and returns how
many numbers are greater than 50."""
def nums_greater_than_50(*args):
    result=[]
    for i in args:
        if i>50:
            result.append(i)
    return result
print(nums_greater_than_50(12,43,55,66,78,89,0,76,3234,22,1))