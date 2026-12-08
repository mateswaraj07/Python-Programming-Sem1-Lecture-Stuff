import numpy as np
#Row reprents products and columns represents sales 
sales=np.array([[100,200,300,400,500],
                [150,250,350,450,550],
                [120,220,320,420,520]])
print(sales)

products=np.array(["Laptop","Mouse","Headphones","Mobile","Laptop stand"])
#Total sales per product
print("Total sales per product:")
total_sales=sales.sum(axis=0)
print(total_sales)
#Average sales per day
print("Average sales per day:")
average_sales=sales.mean(axis=1)
print(average_sales)
#Daily sales for each product
print("Daily sales for each product:")
daily_sales=sales.sum(axis=1)
print(daily_sales)
#Best selling product
best_selling=np.argmax(total_sales)
print("Best selling product:")
print(products[best_selling])