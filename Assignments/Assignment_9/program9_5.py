def main():
    print("Enter a number:")
    No = int(input())

    if No % 3 == 0 and No % 5 == 0:
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")


main()