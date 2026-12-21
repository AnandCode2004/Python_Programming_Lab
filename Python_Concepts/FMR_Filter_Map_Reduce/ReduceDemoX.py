from functools import reduce

CheckEven = lambda No:(No % 2 == 0)

Increment = lambda No:No+1

Addition = lambda A,B:A+B

def main():
    Data = []

    Size = int(input("Enter the number of elements : "))

    print("Please enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("User enter data : " , Data)

    FData = list(filter(CheckEven,Data))
    print("Data after filter : ",FData)

    MData = list(map(Increment,FData))
    print("Data after map : ",MData)

    RData = reduce(Addition,MData)
    print("Data after reduce :",RData)
    

if __name__ == "__main__":
    main()