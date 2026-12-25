def Perfect(no):
    sum=0

    for i in range(1,no):
        if no % i==0:
            sum=sum+i

    if sum==no:
        print("Perfect Number") 

    else:
        print("Not a perfect Number") 

def main():
    no = int(input("Enter a Number: "))
    
    Perfect(no)        

if __name__=="__main__":
    main()