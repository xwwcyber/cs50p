from random import randint

while True:
    try:
        n = int(input("Level: "))
        if n <= 0:
            raise ValueError
        break
    except ValueError:
        pass

randoms = randint(1, n)

while True:
    try:
        guess = int(input("Guess: "))

        if guess < 1 or guess > n:
            print("Please reenter guess")
            continue

        if guess < randoms:
            print("Too small!")
        elif guess > randoms:
            print("Too large!")
        else:
            print("Just right")
            break
    except ValueError:
        pass