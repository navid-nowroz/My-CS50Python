def main():
    text = input("Input: ")
    st_text = shorten(text)
    print(st_text)


def shorten(input_text):
    st_text = ""
    vowels = "AEIOUaeiou"
    for letter in input_text:
        if letter not in vowels:
            st_text += letter
    return st_text


if __name__ == "__main__":
    main()
