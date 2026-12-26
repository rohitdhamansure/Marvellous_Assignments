Divisible = lambda x : (x % 3 == 0 and x % 5 ==0)

def main():
    print("Enter the Number")
    n = int(input())
    l1=[]
    
    for i in range(n):
        l1.append(int(input("->")))
    
    print(l1)

    print(list(filter(Divisible,l1)))

if __name__ == "__main__":
    main()