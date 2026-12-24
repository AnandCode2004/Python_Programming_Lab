def main():
    print("Enter a number:")
    No = int(input())

    Fact = 1

    for i in range(1, No + 1):
        Fact = Fact * i

    print("Factorial is:", Fact)


main()