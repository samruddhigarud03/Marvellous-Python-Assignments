def Rev(no):
    rev = 0

    while no > 0:
        digit = no % 10
        rev = rev * 10 + digit
        no = no // 10

    print("Reverse:", rev)
    
def main():

    no = int(input("Enter a number: "))
    Rev(no)

if __name__=="__main__":
    main()