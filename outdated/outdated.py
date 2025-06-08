Months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]

def main():
    while True:
        try:
            Full_Date = input("Date: ")
            if "/" in Full_Date:
                Month, Day, Year = Full_Date.split("/")
            else:
                hf_Date, Year = Full_Date.split(",")
                Month_str, Day = hf_Date.split()
                Month = Months.index(Month_str) + 1

            Month, Day , Year = [ int(Month), int(Day), int(Year) ]
            Date_ass(Month, Day)
            anno_Domini(Year, Month, Day)
            break
        except:
            pass

def Date_ass(Month, Day):
    assert 0 < int(Month) < 13
    assert 0 < int(Day) < 32

def anno_Domini(Year, Month, Day):
    print(f"{Year}-{Month:02}-{Day:02}")

if __name__ == "__main__":
    main()