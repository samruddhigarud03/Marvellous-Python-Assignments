#write a lambda function which accepts two number and returns minimum number

Min = lambda no1 , no2 : no1 if no1<no2 else no2

def main():
    no1 = int(input("Enter first number :"))
    no2 = int(input("Enter second number :"))
    
    print("Min number is :",Min(no1,no2))
    
if __name__=="__main__":
    main()