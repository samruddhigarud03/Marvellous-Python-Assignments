def Binary(n):
    b="" 

    while n>0:
        r=n%2
        b=str(r)+b
        n=n//2

    print("Binary:",b)

def main():
    n = int(input("Enter a Number: "))
    
    Binary(n)

if __name__=="__main__":
    main()