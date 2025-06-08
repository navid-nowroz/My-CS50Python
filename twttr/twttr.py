text = input("Input: ")
vowel = "aeiouAEIOU"

for x in text:
    if x not in vowel:
        print(x, end = "")
print()
