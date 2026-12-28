import datetime
# Return current date
def current_date():
    return datetime.date.today()
# Calculate 10% discount
def discount(price):
    return price - (price * 10 / 100)