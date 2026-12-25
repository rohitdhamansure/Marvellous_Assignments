def CheckPerfect(n):
    Sum = 0
    for i in range(1,n):
        if(n % i == 0):
            Sum = Sum + i

    if Sum == n:
        print("Perfect Number :")
    else:
        print("Not Perfect Number :")

def main():
    print("Enter Number : ")
    n = int(input())

    CheckPerfect(n)

if __name__ == "__main__":
    main()
        
