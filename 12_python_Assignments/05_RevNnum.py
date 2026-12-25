def RevNnum(n):
    for i in range(n,0,-1):
        print(i,end=" ")

def main():
    print("enter the number :")
    n = int(input())
    RevNnum(n)

if __name__ == "__main__":
    main()
