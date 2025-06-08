import inflect

p = inflect.engine()

def main():
    Names = []
    get_list(Names, "Name: ")
    adieu = "Adieu, adieu, to"
    names_string = p.join(Names)
    print(f"{adieu} {names_string}")


def get_list(list, Input = "Input: "):
    while True:
        try:
            list.append(input(Input))
        except EOFError:
            break

if __name__ == "__main__":
    main()