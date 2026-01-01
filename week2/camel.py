camel = input("camelCase: ")

snake = ""

for i in range(len(camel)):
    if camel[i].isupper():
        snake += f"_{camel[i].lower()}"
    else:
        snake += camel[i]


print("snake_case: ",snake)