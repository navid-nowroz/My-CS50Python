import requests
import sys


bit_api = "https://api.coindesk.com/v1/bpi/currentprice.json"


def main():
    bit_num = get_bit()
    per_bit = bit_price()
    price = bit_num * per_bit
    print(f"${price:,.4f}")


def bit_price(currency = "USD"):
    bit_rate = requests.get(bit_api).json()["bpi"][currency]["rate"].replace(",", "")
    return float(bit_rate)


def get_bit():
    try:
        x = sys.argv[1]
        return float(x)
    except ValueError:
        print("Command-line argument is not a number")
        sys.exit(1)
    except IndexError:
        print("Missing command-line argument")
        sys.exit(1)


if __name__ == "__main__":
    main()
