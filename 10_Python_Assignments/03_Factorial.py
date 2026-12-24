def Factorial(n):
    fact = 1
    for i in range(n,0,-1):
        fact = fact * i
    return fact    
def main():
    print("Enter Number : ")
    n = int(input())

    fact = Factorial(n)
    print("Factorial is : ",fact)
if __name__ == "__main__":
    main()    