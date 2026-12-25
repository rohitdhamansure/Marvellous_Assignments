def Display(n):
    if n>=75:
        print("Distinction")
    elif n>=60:
        print("First Class")
    elif n>=50:
        print("Second Class")
    else:
        print("Fail")

def main():
    print("Enter the Number : ")
    n = int(input())

    Display(n)

if __name__ == "__main__":
    main()
    