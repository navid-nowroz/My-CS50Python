#Importing all the modules needed.
import csv
from tabulate import tabulate
import sys


#Defining the main function.
def main():
    opFile = Gfile()
    data = get_data(opFile)
    show_table(data)


#Getting the file.
def Gfile():
    if len(sys.argv) < 2:
        sys.exit("Too few arguments.")
    elif len(sys.argv) > 2:
        sys.exit("Too many arguments.")
    elif not sys.argv[1].endswith(".csv"):
        sys.exit("Not a CSV file.")
    else:
        return sys.argv[1]

#Defining the result giver.
def show_table(data):
    print(tabulate(data, headers="keys", tablefmt="grid"))


#Defining data collector.
def get_data(the_file):
    data = []
    try:
        with open(the_file) as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append(row)
            return data
    except FileNotFoundError:
        sys.exit("File does not exist")


#Running the main function conditionally.
if __name__ == "__main__":
    main()
