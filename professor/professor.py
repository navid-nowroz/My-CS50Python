import random


def main():
    score = 0
    n = get_level()
    for _ in range(10):
        x, y, z = generate_integer(n)
        try:
            f = int(input(f"{x} + {y} = "))
            if f == z:
                score +=1
            else:
                raise ValueError
        except:
            print("EEE")
            for i in range(2):
                f = int(input(f"{x} + {y} = "))
                if f != z:
                    if i == 1:
                        print("EEE")
                        print(f"{x} + {y} = {z}")
                    else:
                        print("EEE")
                else:
                    break
    print(f"Score: {score}")

def get_level():
    while True:
        try:
            n = int(input("Level: "))
            if n not in range(1, 4):
                raise ValueError
            return n
        except:
            pass

def generate_integer(level):
    if level == 1:
        x = random.randint(0, 9)
        y = random.randint(0, 9)
    elif level == 2:
        x = random.randint(10, 99)
        y = random.randint(10, 99)
    else:
        x = random.randint(100, 999)
        y = random.randint(100, 999)
    z = x + y
    return x, y, z

if __name__ == "__main__":
    main()
