

def print_Even(No):

    for i in range(2,No+1):
        if (i % 2 == 0):
            print(i)

            

def main():
    Value = int(input("Enter number : "))

    print_Even(Value)

if __name__ == "__main__":
    main()