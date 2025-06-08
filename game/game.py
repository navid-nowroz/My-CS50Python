import random


def main():
    lvl = random.randint(1, get_pinteger("Level: "))
    while True:
        guess = get_pinteger("Guess: ")
        if guess == lvl:
            print("Just right!")
            break
        elif guess > lvl:
            print("Too large!")
        elif guess < lvl:
            print("Too small!")


def get_pinteger(Input):
    while True:
        try:
            number = int(input(Input))
            assert number > 0
            return number
        except:
            pass

if __name__ == "__main__":
    main()