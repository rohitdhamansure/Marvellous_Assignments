def CheckPallindrome(n):
    rev = 0
    key = n
    while n > 0:
        temp = n
        rev = (rev * 10)+temp % 10
        n = n // 10
    if key == rev :
        print("Number is pallindrome",key)
    else:
        print("Number is not pallindrome",key)
def main():
    print("Enter the number")
    n = int(input())

    CheckPallindrome(n)

if __name__ == "__main__":
    main()

