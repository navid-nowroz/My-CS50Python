amount = 50
acceptance = [25, 10, 5]
while True:
    if amount > 0:
        print(f"Amount Due: {amount}")
        got = int(input("Insert Coin: "))
        if got in acceptance:
            amount -= got
    else:
        print(f"Change Owed: {-amount}")
        break