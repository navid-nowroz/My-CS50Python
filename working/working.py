import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    mh = 12
    mm = 59
    if period := re.search(
        r"([\d]{1,2})\:?([\d]{1,2})? (AM|PM) to ([\d]{1,2})\:?([\d]{1,2})? (AM|PM)",
          s.strip()
    ):
        if (
            (int(period[1]) > mh < int(period[4])) or
            (int(period[2] or 0) > mm < int(period[5] or 0))
        ):
            raise ValueError
        start = int(period[1])
        finish = int(period[4])
        if period[3] == "PM" :
            if int(period[1]) != 12:
                start = int(period[1]) + mh
            else:
                start = 12
        else:
            if int(period[1]) == 12:
                start = 0
        if period[6] == "PM" :
            if int(period[4]) != 12:
                finish = int(period[4]) + mh
            else:
                finish = 12
        else:
            if int(period[4]) == 12:
                finish = 0

        return f"{start:02}:{(period[2] or 0):02} to {finish:02}:{(period[5] or 0):02}"
    else:
        raise ValueError


if __name__ == "__main__":
    main()
