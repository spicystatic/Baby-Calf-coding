salesperson_name = input("What is your name?: ")
sales_total = float(input("What was are your sales totals?: "))

commission = round(sales_total * 13/100 , 2)

print(f"{salesperson_name} you have earned a total of {commission}")