# write a lambda function using filter() which accepts list of numbers and returns list of numbers divisible by both 3 and 5
Num = lambda no : no%3==0 and no%5==0 

def main():
    Data = [10, 15, 20, 30, 45, 50, 60]
    print("Input list is:",Data)

    FData=list(filter(Num,Data))
    print("Number divisible by 3 and 5 are:",FData)

if __name__=="__main__":
    main()