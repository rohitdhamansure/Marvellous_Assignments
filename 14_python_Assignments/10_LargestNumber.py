Largest = lambda a,b,c : a if a>b and a>c  else( b if b> c  else c) 

def main():
    print("Enter the Number : ")
    a = int(input())
    print("Enter the Number : ")
    b = int(input())
    print("Enter the Number : ")
    c = int(input())

    print(Largest(a,b,c))

if __name__ == "__main__":
    main()
