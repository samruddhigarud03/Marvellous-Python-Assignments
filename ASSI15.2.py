# write a lambda function using filter() which accepts list of numbers and return list even number

Even = lambda no : no%2==0

def main():
    Data=[1,2,3,4,5,6,7,8,9,10]
    print("Input list is :",Data)

    FData=list(filter(Even,Data))

    print("Even Number of list is :",FData)

if __name__=="__main__":
    main()