meal = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

total = 0

while True:
    try:
        item = input("Item: ").strip().title()

        
        if item == '':
            raise EOFError
        if item not in meal:
            continue


        if item in meal:
            total += meal[item]
            print(f"Total: ${total:0.2f}")

    except EOFError:
        break