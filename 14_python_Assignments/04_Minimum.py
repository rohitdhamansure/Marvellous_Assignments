minimum = lambda a,b : a if a<b else b

def main():
    print("Enter First Number : ")
    a = int(input())
    print("Enter First Number : ")
    b = int(input())

    print(minimum(a,b))

if __name__ == "__main__":
    main()
