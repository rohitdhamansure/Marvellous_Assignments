def Factors(n):
    
    for i in range(1,n+1):
       if  n % i == 0 :
            print(i)


def main():
    print("Enter the number :")
    n = int(input())
    Factors(n)

if __name__ == "__main__":
    main()
