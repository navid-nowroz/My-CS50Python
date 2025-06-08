def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if  not 6 >= len(s) >= 2 or not s[:2].isalpha():
        return False
    elif s.isalpha():
        return True
    else:
        pm = " ,./?!"
        for x in s:
            if x in pm:
                return False
            elif x.isnumeric():
                if x == "0":
                    return False
                elif s[s.index(x):].isnumeric():
                    return True
                else:
                    return False

if __name__ == "__main__":
    main()
