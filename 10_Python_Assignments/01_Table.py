def Table(n):
    for i in range(1,11):
        print(n*i)

def main():
    print("Enter number : ")
    n=int(input())

    Table(n)
    
if __name__ == "__main__":
    main()
