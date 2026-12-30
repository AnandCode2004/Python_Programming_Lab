max_of_three = lambda a, b, c: a if (a >= b and a >= c) else (b if b >= c else c)

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))
    Value3 = int(input("Enter third number : "))

    Result = max_of_three(Value1,Value2,Value3)

    print("Maximum is : " ,Result)

if __name__ == "__main__":
    main()
  