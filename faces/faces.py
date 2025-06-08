def main():
    print(convert(input("Enter your text here -->  ")))


def convert(text):
    return text.replace(":(","🙁" ).replace(":)","🙂")

main()