#Task: Write a Python program that accepts one number and calculates its factorial.


def Factorail(No):

    iFact = 1

    for i in range(1,No+1):
        iFact = iFact * i

    return iFact

def main():
    Value = int(input("Enter the number : "))

    Result = Factorail(Value)
    print(Result)

if __name__ == "__main__":
    main()