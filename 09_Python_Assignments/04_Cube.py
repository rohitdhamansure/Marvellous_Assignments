def Cube(n):
    return n**3

def main():
    print("Enter Number for Cube")
    n = int(input())

    cube = Cube(n)
    print("Cube is : ",cube)

if __name__ == "__main__":
    main()