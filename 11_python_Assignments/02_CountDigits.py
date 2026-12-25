def CountDigit(n):
    count=0
    while n > 0:
        count = count + 1
        n = n // 10
    print("total digits are : ",count)

def main():
    print("Enter the number :")
    n = int(input())
    CountDigit(n)
if __name__ == "__main__":
    main()    