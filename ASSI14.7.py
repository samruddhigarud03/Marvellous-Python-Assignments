#write a lambda function which accepts one number and returns True if Divisible by 5

CheckDiv = lambda no : True if no%5==0 else False

def main():
    no = int(input("Enter number :"))
    print("Number is Divisible by 5 :",CheckDiv(no))

if __name__=="__main__":
    main()