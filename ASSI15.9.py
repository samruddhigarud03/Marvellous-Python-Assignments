# write a lambda function using reduce() which accepts list of numbers and returns the product of all elements
from functools import reduce
Num = lambda no1,no2 : no1*no2

def main():
    Data = [1,2,3,4,5]
    print("Input list is:",Data)

    RData=reduce(Num,Data)
    print("Product of all elements is:",RData)

if __name__=="__main__":
    main()