print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
#pepperoni = input("Pepperoni on pizza? Y or N: ")
#extra_cheese = input("Extra cheese on pizza? Y or N: ")

price = 0 
if size == "S":
    price = 15
    pep = input("Do you want to add pepperoni? Y or N ")
    if pep =="Y":
        price += 2
    extrac = input("Do you want to add extra cheese? Y or N ")
    if extrac == "Y":
        price += 1
    
elif size == "M":
    price = 20
    pep = input("Do you want to add pepperoni? Y or N ")
    if pep == "Y":
        price += 3
    extrac = input("Do you want to add extra cheese? Y or N ")
    if extrac == "Y":
        price +=1
    
elif size == 'L':
    price = 25
    pep = input("Do you want to add pepperoni? Y or N ")
    if pep == "Y":
        price += 3
    extrac = input("Do you want to add extra cheese? Y or N ")
    if extrac == "Y":
        price +=1

print(price)


