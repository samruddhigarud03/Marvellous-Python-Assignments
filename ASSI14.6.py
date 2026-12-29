#write a lambda function which accepts one number and returns True if number is odd otherwise false

Odd = lambda no : True if no%2!=0 else False

def main():
    no=int(input("Enter number :"))

    print("Number is odd:",Odd(no))

if __name__=="__main__":
    main()