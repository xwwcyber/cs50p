def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if len(s) >= 2 and len(s) <= 6:
        if s.isalnum():
            if s[0:2].isalpha():
                for i in range(len(s)):
                    if s[i].isdigit():
                        if not s[i:].isdigit():
                            return False
                        else:
                            break 
                return True
    

main()