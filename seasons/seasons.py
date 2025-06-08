#importing the necessary libraries
from datetime import date
import inflect
import sys


#defining the main function
def main():
    minutes = mins(input("Date of Birth: "))
    print(minutes)


#defining defference
def mins(bday):
    p = inflect.engine()
    Today = date.today()
    try:
        Birthday = date.fromisoformat(bday)
    except:
        sys.exit("Invalid date")
    minutes = str(int(str((Today - Birthday))[:-14])*24*60)
    result = p.number_to_words(minutes, andword='') + " minutes"
    return  result[:1].upper() + result[1:]


if __name__ == "__main__":
    main()
