def SumDigits(n):
    sum=0
    
    while n>0:
        temp=n
        temp = temp % 10
        sum = sum + temp
        n = n // 10
    print("Sum is : ",sum)

def main():
    print("Enter the number")
    n = int(input())
    SumDigits(n)

if __name__ == "__main__":
    main()