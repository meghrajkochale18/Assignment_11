def DigitsSum(No):
    num = 0

    for i in (No):
        num = num + int(i)

    return num

def main():
    value = input("Enter a number : ")

    print("Sum of digits is :", DigitsSum(value))

if __name__ == "__main__":
    main()