def main():
    l = int(input("Enter a length: "))
    b = int(input("Enter breath: "))

    Area(l,b)

def Area(l,b):
    area=l*b
    print("Area :",area)

if __name__=="__main__":
    main()