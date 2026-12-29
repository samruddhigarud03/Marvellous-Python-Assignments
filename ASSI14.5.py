#write a lambda function which accepts one number and returns True if number is even otherwise false

Even = lambda no : True if no%2==0 else False
def main():
    no = int(input("Enter the number : "))

    print("Number is Even :",Even(no))

if __name__=="__main__":
    main()