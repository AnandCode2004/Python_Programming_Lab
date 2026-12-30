#Write a lambda  function which acacepts one number and return True if number is even otherwiese False

def CheckEven(No):
     return (No % 2 == 0)


def main():

    Value = int(input("Enter number : "))

    Result = CheckEven(Value)

    if(Result):
        print(Result)
    else:
        print(Result)

if __name__ == "__main__":
    main()