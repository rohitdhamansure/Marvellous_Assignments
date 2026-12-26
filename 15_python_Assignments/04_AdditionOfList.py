from functools import reduce
Add = lambda x,y : x+y

def main():
    print("Enter the Number")
    n = int(input())
    l1=[]
    
    for i in range(n):
        l1.append(int(input("->")))
    
    print(l1)

    print(reduce(Add,l1))

if __name__ == "__main__":
    main()