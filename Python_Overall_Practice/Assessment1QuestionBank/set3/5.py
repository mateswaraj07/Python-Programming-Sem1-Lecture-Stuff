"""5. Write a function that accepts any number of numeric arguments and returns the
median value."""
def median(*args):
    if len(args) == 0:
        return None
    a = sorted(args)
    n = len(a)
    mid = n // 2
    if n % 2 != 0:
        return a[mid]
    else:
        return (a[mid-1] + a[mid]) / 2
print(median(10, 20, 30, 40, 50))
print(median(10, 20, 30, 40))

"""
#OR
from statistics import median
def med(*args):
    return median(args)
print(med(10, 20, 30, 40, 50))
print(med(10, 20, 30, 40))
"""