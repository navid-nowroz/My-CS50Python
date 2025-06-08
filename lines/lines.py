import sys

def main():
    try:
        argument_check()
        print(get_line(sys.argv[1]))
    except FileNotFoundError:
        sys.exit("File does not exist")

def argument_check():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    elif not sys.argv[1].strip().endswith(".py"):
        sys.exit("Not a python file")


def get_line(file_name = sys.argv[1]):
    with open(file_name) as file:
        lines = file.readlines()
        line_count = len(lines)
        for line in lines:
            if line.strip() == "" or line.strip().startswith("#"):
                line_count -= 1
    return line_count


if __name__ == "__main__":
    main()
