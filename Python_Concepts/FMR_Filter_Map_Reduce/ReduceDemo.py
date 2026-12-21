from functools import reduce

def CheckEven(No):
    return (No % 2 == 0)

def Increment(No):
    return No+1

def Addition(A,B):
    return A+B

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