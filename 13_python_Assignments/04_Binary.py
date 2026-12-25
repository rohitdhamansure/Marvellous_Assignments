def Binary(n):
    
    Binary = ""

    while n > 0:
        Reminder = n % 2
        Binary = str(Reminder) + Binary
        n = n // 2

    print("Binary Equivalent is:", Binary)

def main():
    n = int(input("Enter Number: "))
    Binary(n)

if __name__ == "__main__":
    main()

