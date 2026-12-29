#write a lambda function which accepts two number and return Multiplication

Multi = lambda no1,no2 : no1*no2

def main():
    no1=int(input("Enter first number :"))
    no2=int(input("Enter second number :"))

    print("Addition is:",Multi(no1,no2))

if __name__=="__main__":
    main()