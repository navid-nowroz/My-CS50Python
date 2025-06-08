import csv
mainStr = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
STRS = {"OG":mainStr, "IC":"DMTWSILRUYQNKFEJCAZBPGXOHV", "IIC":"HQZGPJTMOBLNCIFDYAWVEUSRKX", "IIIC":"UQNTLSZFMREHDPXKIBVYGJCWOA"}
def main():
    for key in STRS:
        with open("rotors.csv", "a") as file:
            writer = csv.DictWriter(file, fieldnames = ["rotor", "shuffled"])
            writer.writerow({"rotor":key, "shuffled":"|".join(sumup(STRS[key]))})


def convert(letter):
    return str(mainStr.index(letter) + 1)


def sumup(Str):
    return [convert(x) for x in Str]


if __name__ == "__main__":
    main()
