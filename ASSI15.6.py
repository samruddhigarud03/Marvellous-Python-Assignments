# write a lambda function using reduce() which accepts list of numbers and returns addition of all elements 
from functools import reduce
Add = lambda No1,No2 : No1+No2

def main():
    Data=[1,2,3,4,5]
    print("Input list is:",Data)

    RData=reduce(Add,Data)
    print("Addition  is:",RData)

if __name__=="__main__":
    main()