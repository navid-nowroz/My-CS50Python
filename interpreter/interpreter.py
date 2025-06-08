def main():
    x, y, z = input("Expression: ").split()
    x, z = [int(x), int(z)]


    if y == "+":
        print(f"{(x + z):.1f}")

    elif y == "*":
        print(f"{(x * z):.1f}")

    elif y == "/":
        print(f"{(x / z):.1f}")

    elif y == "-":
        print(f"{(x - z):.1f}")


if __name__ == "__main__":
    main()