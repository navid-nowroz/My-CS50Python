import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
        Groups = (
            re.match(
                r"^([0-9]{1,3})\.([0-9]{1,3})\.([0-9]{1,3})\.([0-9]{1,3})$",ip)
            )
        if Groups:
            if (
                0 <= int(Groups[1]) <= 255 and
                0 <= int(Groups[2]) <= 255 and
                0 <= int(Groups[3]) <= 255 and
                0 <= int(Groups[4]) <= 255 and
                len(Groups.groups()) == 4
            ):
                return True
            else:
                return False
        else:
            return False


if __name__ == "__main__":
    main()
