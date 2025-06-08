"""
filename: TheEnigmaMachine
--------------------------
It's a modern replica of the great encryption machine used by the Nazi's in the WW2.
"""


# importing stuff
import csv
import argparse
import sys



#the main function
def main():
    ...



def menumero(char):
    OG = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if type(char) == str:
        return OG.index(char) + 1
    elif type(char) == int:
        return OG[char - 1]
    else:
        raise("ValueError")


#main function execution
if __name__ == "__main__":
    main()
