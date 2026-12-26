Square = lambda x : x * x

def main():
    print("Enter the Number")
    n = int(input())
    l1=[]

    for i in range(n):
        l1.append(int(input("->")))

    print(l1)
    print(list(map(Square,l1)))

if __name__ ==  "__main__":
    main()

