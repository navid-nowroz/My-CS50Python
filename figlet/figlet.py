import sys
import random
import pyfiglet

fonts = pyfiglet.FigletFont.getFonts()


def main():
    fn = get_font(fonts)
    art = pyfiglet.figlet_format(input("Input: "), font = fn)
    print("Output:", art, sep = "\n")


def get_font(list):
    if len(sys.argv) == 3 and ("--f"== sys.argv[1] or sys.argv[1] =="-f") and (sys.argv[2] in fonts):
        return sys.argv[2]
    elif len(sys.argv) == 1:
        return random.choice(list)
    else:
        sys.exit("Invalid usage")


if __name__ == "__main__":
    main()