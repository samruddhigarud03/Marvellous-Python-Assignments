# write a lambda function using filter() which accepts list of strings and returns list of string having length greater than 5
Len = lambda s: len(s) > 5

def main():
    Data = ["Apple", "Banana", "Python", "Hi", "Computer", "Hello"]
    print("Input list is:",Data)

    RData=list(filter(Len,Data))
    print("string  is:",RData)

if __name__=="__main__":
    main()