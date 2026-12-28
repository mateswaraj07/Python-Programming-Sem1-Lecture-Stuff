import math
# Calculate 10% tax
def calculate_tax(salary):
    tax = salary * 10 / 100
    return tax
# Round salary to nearest higher integer
def round_salary(salary):
    return math.ceil(salary)