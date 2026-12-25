def ReverseNum(n):
    rev = 0
    while n > 0:
        temp = n
        rev = (rev * 10)+temp % 10
        n = n // 10
    print("Reverse number is :",rev)

def main():
    print("Enter the number :")
    n = int(input())
    ReverseNum(n)

if __name__ == "__main__":
    main()    
