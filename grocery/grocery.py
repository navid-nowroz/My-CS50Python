def main():
    gr_dict = {}

    while True:
        try:
            item = (input().upper().strip())
            if item not in gr_dict:
                gr_dict[item] = 1
            else:
                gr_dict[item] += 1

        except EOFError:
            print()
            print_gro_dict(gr_dict)
            break

        for x in sorted(lists):
            print(f"{lists[x]} {x}")


if __name__ == "__main__":
    main()