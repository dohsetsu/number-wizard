import random

def feedback(secret: int, guess: int) -> str:
    """Return 'low', 'high', or 'correct' comparing guess to secret."""
    if guess < secret:
        return "low"
    if guess > secret:
        return "high"
    return "correct"

def play():
    secret = random.randint(1, 50)
    print("I'm thinking of a number between 1 and 50.")
    while True:
        guess = input("Your guess: ")
        if not guess.isdigit():
            print("Please type a number.")
            continue
        g = int(guess)
        result = feedback(secret, g)
        if result == "low":
            print("Too low.")
        elif result == "high":
            print("Too high.")
        else:
            print("You got it!")
            return

if __name__ == "__main__":
    play()
