def AllEven(n):
    for i in range(n+1):
        if i % 2 == 0:
            print(i,end=" ")
def main():
    print("Enter number")
    n = int(input())

    AllEven(n)
if __name__ == "__main__":
    main()                