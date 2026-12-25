def main():
    no = int(input("Enter a number: "))

    Number(no)

def Number(no):

    for i in range(no,0,- 1):
         print(i,end=" ")


if __name__=="__main__":
    main()