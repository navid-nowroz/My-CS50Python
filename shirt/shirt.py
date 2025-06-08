#Importing necessary libraries.
import sys
from PIL import Image, ImageOps
from os.path import splitext


#Defining main function.
def main():
    #Checking the CL arguments and getting the input
    Input, Output = Ginput()
    Mask = "shirt.png"
    Opymez(Input, Output, Mask)


#Getting the filename.
def Ginput():
    #Checking Sys.argv len
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    #Checking file extentions
    elif not Ichextension(sys.argv[1]):
        sys.exit("Invalid input")
    elif not Ichextension(sys.argv[2]):
        sys.exit("Invalid output")
    #Matching file extentions
    elif not Maxtension(sys.argv[1], sys.argv[2]):
        sys.exit("Input and output have different extension")
    #Returning the Filenames
    else:
        return sys.argv[1], sys.argv[2]

    #Defining Ichextention;
def Ichextension(kichu):
    return (
        splitext(kichu)[1] in [".jpg", ".jpeg", ".png"]
    )

    #Defining Maxtension;
def Maxtension(eta, seta):
    return(
        splitext(eta)[1] == splitext(seta)[1]
    )


#Operating the Image:
def Opymez(Input, Output, Mask):
    #Opening the image
    try:
        imagefile = Image.open(Input)
    except FileNotFoundError:
        sys.exit("Input does not exist")
    #Opening the shirt and getting the size
    shirtfile = Image.open(Mask)
    size = shirtfile.size
    #Opening the muppet and Processing
    muppet = ImageOps.fit(imagefile, size)
    muppet.paste(shirtfile, shirtfile)
    muppet.save(Output)


#Executing main function.
if __name__ == "__main__":
    main()
