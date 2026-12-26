from functools import reduce
largest = lambda x,y : x if x>y else y

def main():
    print("Enter the Number")
    n = int(input())
    l1=[]
    
    for i in range(n):
        l1.append(int(input("->")))
    
    print(l1)

    print(reduce(largest,l1))

if __name__ == "__main__":
    main()