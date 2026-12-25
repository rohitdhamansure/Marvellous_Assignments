def Calculator(a,b):
    print("Addition is : ",a+b)
    print("Substraction is :",a-b)
    print("Multiplication is :",a*b)
    print("Division is :",a/b)
def main():
    print("Enter First Number : ")
    a = int(input())  
    print("Enter Second Number : ")
    b = int(input())

    Calculator(a,b)
if __name__ == "__main__":
    main()
           
     