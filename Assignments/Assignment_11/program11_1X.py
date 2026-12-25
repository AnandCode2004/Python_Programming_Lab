
#    Write a program which accepts one number and checks wheter it is prime or not.

#    Input : 11
#    Ouput : Prime Number


def CheckPrime(iNo):

    if iNo <= 1:
        return False

    for i in range( 2, (iNo // 2) + 1):

        if((iNo % i) == 0):
            return False

    return True   # aligned with 'for', NOT inside it

def main():

    iValue = int(input("Enter the number : "))

    bRet = CheckPrime(iValue)

    if(bRet == True):
        print("it is prime number. ")
    else:
        print("it not prime number.")

if __name__ == "__main__":
    main()
