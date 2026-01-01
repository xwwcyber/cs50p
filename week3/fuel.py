while True:
    try: 
        temp = input("Fraction: ").strip()
        x,z = temp.split('/')
        x = int(x)
        z = int(z)

        if x > z:
            raise ValueError
        if z == 0:
            raise ZeroDivisionError
        

        percent = (x/z)*100

        if percent == 0:
            print("E")
        elif percent == 100:
            print("F")
        else:
            print(f"{percent:0.1f}%")
        break

    except ValueError:
        pass

    except ZeroDivisionError:
        pass