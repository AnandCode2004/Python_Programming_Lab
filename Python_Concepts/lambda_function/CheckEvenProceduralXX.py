def CheckEven(No):
    if(No % 2 == 0):
        return True
    else:
        return False

Result = CheckEven(10)

if(Result == True):
    print("it is Even number.")
else:
    print("it is odd number.")