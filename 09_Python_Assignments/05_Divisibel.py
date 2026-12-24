def Divide(n):
    if n % 3 ==0 and n % 5 == 0:
        print("the number is divisble by 3 and 5 : ",n)
    else:
        print("the number is not divisble by 3 and 5 : ",n)
def main():
    print("Enter the number : ")
    n = int(input())

    Divide(n)
if __name__ == "__main__":
    main()
