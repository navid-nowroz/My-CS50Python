camelCase = input("camelCase: ")

print("snake_case: ", end = "")
for ch in camelCase:
    if ch.isupper():
        print("_" + ch.lower(), end = "")
    else:
        print(ch, end = "")
print()