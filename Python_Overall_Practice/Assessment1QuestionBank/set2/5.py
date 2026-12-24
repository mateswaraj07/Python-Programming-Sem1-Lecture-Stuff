"""5. Write a function that accepts any number of numeric arguments and returns the
second largest number. Return None if fewer than two numbers are provided"""
def second_largest(*args):
    if len(args) < 2:
        return None
    large = s_large = None
    for i in args:
        if large is None or i > large:
            s_large = large
            large = i
        elif i != large and (s_large is None or i > s_large):
            s_large = i
    return s_large
print(second_largest(10, 25, 5, 30, 40, 30))