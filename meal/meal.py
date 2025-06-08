def main():
    time = convert(input("What time is it ? "))

    if 7 <= time <= 8:
        print("breakfast time")
    elif 12 <= time <= 13:
        print("lunch time")
    elif 18 <= time <= 19:
        print("dinner time")


def convert(time):
        x, y = time.split(":")
        x, y = [int(x), int(y)]
        return x + (y/60)
if __name__ == "__main__":
    main()