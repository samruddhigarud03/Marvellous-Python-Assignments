#write a lambda function which accepts one number and return square of that number

square = lambda no : (no*no)
     
def main():
    no = int(input("Enter number:"))
    square(no)
    print("Square of number is:",square(no))
    
if __name__=="__main__":
    main()