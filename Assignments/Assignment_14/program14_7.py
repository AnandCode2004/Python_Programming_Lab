#Write a lambda  function which acacepts one number and return True if Divisible by 

CheckEven = lambda No:(No % 5 == 0)


def main():

    Value = int(input("Enter number : "))

    Result = CheckEven(Value)

    if(Result):
        print(Result)
    else:
        print(Result)

if __name__ == "__main__":
    main()