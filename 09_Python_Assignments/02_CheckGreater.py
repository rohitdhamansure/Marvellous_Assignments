def CheckGreater(a,b):
    if a > b:
        print("Greater number is : ",a)
    elif b > a:
        print("Grater Number is : ",b)
    else:
        print("both are equal")

def main():
    print("Enter first number : ")
    a=int(input())
    print("Enter second number : ")
    b=int(input())

    CheckGreater(a,b)

if __name__ == "__main__":
    main()