def CheckVowel(a):
    if a in 'aAeEiIoOuU':
        print("this is vowel ",a)
    else:
        print("this is conconent ",a)
def main():
    print("Enter the character : ")
    a = input()
    CheckVowel(a)
if __name__ == "__main__":
    main()                