print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("How much tip would you like to give? 10, 12, or 15? "))
split = int(input("How many people should slit the bill "))


tip_percentage = tip/100

total_bill = bill * tip_percentage
realbill = bill + total_bill

split_bill = realbill / split

print(f"Each person should pay: ${split_bill:.2f}")