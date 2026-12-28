 # 2. Define a function grade(marks) inside it.
def grade(marks):
    # 3. Return grades according to the following conditions:
    # Marks	Grade
    # 75 and above	A
    # 60–74	B
    # 40–59	C
    # Below 40	Fail
    if marks>=75:
        return 'A'
    elif marks>=60:
        return 'B'
    elif marks>=40:
        return 'C'
    else:
        return 'F'