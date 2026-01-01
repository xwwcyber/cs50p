amount = 50
inserts = [25,15,5]

while amount >= 0:
    print("Amount Due: ",amount)
    insert = int(input("Insert Coin: "))
    if insert in inserts:
        amount =amount - insert
        if amount <= 0:
            print("Change Owed:",amount * -1 )
            break