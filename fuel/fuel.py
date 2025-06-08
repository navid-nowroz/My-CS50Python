def main():
    x, y = get_frac()
    percentage = mk_per(x, y)
    if percentage <= 1:
        print("E")
    elif percentage >= 99:
        print("F")
    else:
        print(f"{round(percentage)}%")


def get_frac():
    while True:
         try:
            val = input("Fraction: ")
            x, y = val.split("/")
            x, y = int(x), int(y)
            if x > y or y == 0:
                pass
            else:
                return x, y
         except (ValueError, ZeroDivisionError):
            pass


def mk_per(x, y):
    return x * (100 / y)


if __name__ == "__main__":
    main()