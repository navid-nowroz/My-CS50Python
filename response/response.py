#Importing the libraries
import validators


#Defining the main function
def main():
    if right := validators.email(
        input("What's your email address? ").strip()
        ):
        print("Valid")
    else:
        print("Invalid")


#Executing the main function
if __name__ == "__main__":
    main()
