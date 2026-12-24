"""1. Write a single list comprehension that generates the squares of all odd numbers from
1 through 15."""
squares=[i**2 for i in range(1,15+1) if i%2!=0 ]
print(squares)

#[expression for variable in sequence if condition]