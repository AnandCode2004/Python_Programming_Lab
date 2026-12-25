
#    Write a program which accepts one number and checks wheter it is prime or not.

#    Input : 11
#    Ouput : Prime Number


def CheckPrime(iNo):

    iSum = 0
    
    for i in range( 2, (iNo // 2) + 1):
    
        if((iNo % i) == 0):
            iSum = iSum + i
        
    if(iSum == 0):
        print("it is a prime number.")
    else:
        print("it is not prime number.")
    

def main():


    iValue = int(input("Enter the number : "))

    CheckPrime(iValue)

    

if __name__ == "__main__":
    main()
