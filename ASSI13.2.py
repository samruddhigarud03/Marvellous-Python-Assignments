def Area(r):
    area = 3.14*r*r
    print("Area :",area)


def main():
    r = int(input("Enter a Radius: "))
    
    Area(r)

if __name__=="__main__":
    main()