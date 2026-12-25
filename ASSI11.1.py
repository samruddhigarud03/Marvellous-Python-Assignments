def prime(No):

    if No<=1:
        print("Not a prime number")
    else:
        for i in range(2,No):
            if No%i==0:
                print("Number is not prime")
                break
        else:
            print("Number is prime")

def main():
    No = int(input("Enter number :"))

    prime(No)

if __name__=="__main__":
    main()