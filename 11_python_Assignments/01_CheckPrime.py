def CheckPrime(n):
    for i in range(2,n):
        if n % 2 == 0:
            print("not prime")
            return
    print("is prime",n)
def main():
    n = int(input("enter the no."))
    CheckPrime(n)
if __name__ == "__main__":
    main()
                