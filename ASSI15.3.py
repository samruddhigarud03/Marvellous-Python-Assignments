# write a lambda function using filter() which accepts list of numbers and return list odd number

CheckOdd = lambda No : No%2!=0

def main():
    Data = [1,2,3,4,5,6,7,8,9,10]
    print("Input data is:",Data)

    FData = list(filter(CheckOdd,Data))
    print("Odd data list list is :",FData)

if __name__=="__main__" :
    main()


