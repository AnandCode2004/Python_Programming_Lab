#Write a program which accpets one number and prints sum of first N natural numbers 

def Sum_n(No):

    Sum = 0
    for i in range(1,No+1,1):
        Sum = Sum + i
    return Sum

def main():
    Value = int(input("Enter number : "))

    Result = Sum_n(Value)

    print(Result)

if __name__ == "__main__":
    main()