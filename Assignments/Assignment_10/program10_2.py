# Write a program which accpets one number and prints multiplication table of that number.

def Table(No):

    
    for i in range(1,11):
        Result = No * i
        print(f"{No} * {i} = " , Result)


def main():
    Value = int(input("Enter number : "))

    Table(Value)

if __name__ == "__main__":
    main()