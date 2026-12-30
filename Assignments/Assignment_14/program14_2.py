# write a lamba function which accpets one number and returns Cube of that number.

Cube = lambda No : No**3

def main():
    Value = int(input("Enter one number : "))
    Result = Cube(Value)

    print(f"Cube of {Value} is : ",Result)

if __name__ == "__main__":
    main()