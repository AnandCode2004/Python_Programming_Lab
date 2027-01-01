def Cube(no):
    return(no*no*no)

def main():
    Value = int(input("Enter number : "))

    Result = Cube(Value)

    print(Result)


if __name__ == "__main__":
    main()