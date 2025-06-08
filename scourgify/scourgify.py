#importing the necessary modules.
import sys
import csv


#Defining the main function.
def main():
    before_file, after_file = get_file()
    Data = RxData(before_file)
    WrxData(after_file, Data)


#Getting the filename.
def get_file():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    elif not sys.argv[1].endswith(".csv") or not sys.argv[2].endswith(".csv"):
        sys.exit("Not a csv file.")
    else:
        return sys.argv[1], sys.argv[2]


#Getting the data.
def RxData(TheFile):
    data = []
    try:
        with open(TheFile) as file:
            reader = csv.DictReader(file)
            for row in reader:
                first = row["name"].split(",")[1].strip()
                last = row["name"].split(",")[0].strip()
                data.append({"first": first, "last": last, "house" : row["house"]})
            return data
    except FileNotFoundError:
        sys.exit(f"Could not read {TheFile}")


#Writting the data.
def WrxData(TheFile, TheDict):
    with open(TheFile, "w") as file:
        writer = csv.DictWriter(file, fieldnames=["first", "last", "house"])
        writer.writeheader()
        writer.writerows(TheDict)


#Executing the main function.
if __name__ == "__main__":
    main()
