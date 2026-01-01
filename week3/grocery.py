dir = {}
while True:
    try:
        item = input().upper()
        
        if item in dir:
            dir[item] += 1
        else:
            dir[item] = 1


    except EOFError:
        break

for item in sorted(dir):
    print(f"{dir[item]} {item}")