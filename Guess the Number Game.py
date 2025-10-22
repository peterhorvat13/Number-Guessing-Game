import random

randomnum = random.randint(1, 100)
limit = 5
guesscount = 0

print("GUESS THE NUMBER BETWEEN 1 AND 100")

while guesscount < limit:
    guess = int(input("ENTER YOUR GUESS: "))
    guesscount += 1

    if guess == randomnum:
        print("WELL DONE, THAT IS CORRECT!")
        break
    elif guess > randomnum:
        print("TOO HIGH, GUESS AGAIN")
    else:
        print("TOO LOW, GUESS AGAIN")

if guess != randomnum:
    print(f"GAME OVER! THE CORRECT NUMBER WAS {randomnum}.")
