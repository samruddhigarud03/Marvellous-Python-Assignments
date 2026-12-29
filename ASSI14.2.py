#write a lambda function which accepts one number and returns cube of that number 

cube = lambda no : no*no*no

def main():
    no = int(input("Enter number :"))
    print("Cube of number is :",cube(no))

if __name__=="__main__":
    main()