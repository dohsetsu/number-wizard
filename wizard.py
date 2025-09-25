import random

def play():
    secret = random.randint(1, 20)
    print("I'm thinking of a number between 1 and 20.")
    while True:
        guess = input("Your guess: ")
        if not guess.isdigit():
            print("Please type a number.")
            continue
        g = int(guess)
        if g < secret:
            print("Too low.")
        elif g > secret:
            print("Too high.")
        else:
            print("You got it!")
            return

if __name__ == "__main__":
    play()
