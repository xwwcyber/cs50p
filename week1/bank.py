text = input("Greetings: ")

if text == "hello" or text =="Hello":
    print("$0")
elif text[:1] == "h" or text[:1] == "H":
    print("$20")
else:
    print("$100")