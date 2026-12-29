# write a lambda function using reduce() which accepts list of numbers and return list maximum elements 
from functools import reduce
MinEle = lambda No1,No2 : No1 if No1<No2 else No2

def main():
    Data=[10,2,54,22,85,45,34,1,6]
    print("Input list is:",Data)

    RData=reduce(MinEle,Data)
    print("Minimum element from list is:",RData)

if __name__=="__main__":
    main()

