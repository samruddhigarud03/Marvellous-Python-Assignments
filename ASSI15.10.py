# write a lambda function using filter() which accepts list of numbers and returns the count of even numbers 
Even = lambda no : no%2==0 

def main():
    Data = [10, 15, 20, 30, 45, 50, 60]
    print("Input list is:",Data)

    FData=list(filter(Even,Data))
    print("Even number data is:",FData)
    print("Count is",len(FData))

if __name__=="__main__":
    main()