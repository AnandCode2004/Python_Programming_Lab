def ChkGreater(No1, No2):
    if No1 > No2:
        print(No1, "is greater")
    elif No2 > No1:
        print(No2, "is greater")
    else:
        print("Both numbers are equal")


def main():
    print("Enter first number:")
    A = int(input())

    print("Enter second number:")
    B = int(input())

    ChkGreater(A, B)


main()