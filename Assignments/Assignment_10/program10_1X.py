#Write a program which accpets one number and prints sum of first N natural numbers 

def Sum_n(Data_list):

    Sum = 0
    for i in range(0,len(Data_list)):  #  for no in Data_List:
        Sum = Sum + Data_list[i]
    return Sum

def main():

    Data = []

    Size = int(input("Enter number of elements : "))

    print("Enter the elements : ")

    for X in range(Size):
        no = int(input())
        Data.append(no)

    Result = Sum_n(Data)
    print( "Summation of list : " ,Result)

 

if __name__ == "__main__":
    main()