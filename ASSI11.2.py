def Count(No):

    count = 0

    while No > 0:
       No = No // 10
       count = count + 1

    print("Count of digits:", count)


def main():
    No = int(input("Enter a number: "))
    Count(No)

if __name__=="__main__":
    main()