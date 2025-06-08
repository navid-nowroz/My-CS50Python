def main():
    check_hello(input("By what were you greeted?  ").strip().lower())


def check_hello(something):
    if something.startswith("hello"):
        print("$0")

    elif something.startswith("h"):
        print("$20")

    else:
        print("$100")


if __name__ == "__main__":
    main()