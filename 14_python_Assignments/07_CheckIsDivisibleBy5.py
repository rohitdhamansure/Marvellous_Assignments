IsDivisible = lambda n : n % 5 == 0

def main():
    print("Enter the Number : ")
    n = int(input())

    print(IsDivisible(n))

if __name__ == "__main__":
    main()
