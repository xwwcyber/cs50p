x,y,z = input("Expression: ").strip().split(' ')
x = int(x)
z = int(z)

match y:
    case '+':
        print(f"{x+z:.1f}")
    case '-':
        print(f"{x-z:.1f}")
    case '*':
        print(f"{x*z:.1f}")
    case '/':
        print(f"{x/z:.1f}")
    case _:
        print("ERROR")
