def NSum(n):
    Sum=0
    for i in range(1,n+1):
        Sum=Sum + i
    print("Sum of N natural Number is : ",Sum)
def main():
    print("Enter number:")
    n = int(input())
    NSum(n)
if __name__ == "__main__":
    main()
                