def Palindrome(No):
    a = ""

    for i in str(No) :
        a = i + a

    if int(No) == int(a):
        print("The number is a Palindrome.")
    else:
        print("The number is not a Palindrome.")

def main():
    value = int(input("Enter a number : "))

    Palindrome(value)

if __name__ == "__main__":
    main()