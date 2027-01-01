def print_Odd(No):

    for i in range(1,No+1):
        if (i % 2 != 0):
            print(i)

def main():
    Value = int(input("Enter number : "))

    print_Odd(Value)

if __name__ == "__main__":
    main()