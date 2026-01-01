text = ["a","e","i","o","u"]
result = ""

temp = input("Input: ")
for i in range(len(temp)):
    if temp[i].lower() not in text:
        result += temp[i]
print("Outout:",result)
