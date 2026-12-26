String = lambda x : len(x) >= 5

def main():
    print("Enter the Number")
    n = int(input())
    l1=[]
    
    for i in range(n):
        l1.append((input("->")))
    
    print(l1)

    print(list(filter(String,l1)))

if __name__ == "__main__":
    main()