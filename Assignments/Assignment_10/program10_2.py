def main():
    print("Enter a number:")
    No = int(input())

    Sum = 0

    for i in range(1, No + 1):
        Sum = Sum + i

    print("Sum is:", Sum)


main()