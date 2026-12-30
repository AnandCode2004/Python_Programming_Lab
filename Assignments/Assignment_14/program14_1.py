# write a lamba function which accpets one number and returns square of that number.

Square = lambda No : No*No

def main():
    Value = int(input("Enter one number : "))
    Result = Square(Value)

    print(f"Square of {Value} is : ",Result)

if __name__ == "__main__":
    main()