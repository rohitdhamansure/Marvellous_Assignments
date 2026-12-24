def Square(a):
    return a*a

def main():
    print("Enter Number : ")
    a = int(input())
    
    sq=Square(a)
    print("Square is : ",sq)

if __name__ == "__main__":
    main()    