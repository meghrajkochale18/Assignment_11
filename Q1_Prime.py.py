def ChkPrime(No):
    a = 0

    if (No <= 1) :
        a = 1

    for i in range(2,No) :
        if (No % i == 0) :
            a = 1

    if (a == 0) :
        print("The number is a prime number.")
    else:
        print("The number is not a prime number.")

def main():
    value = int(input("Enter a number : "))

    ChkPrime(value)

if __name__ == "__main__" :
    main()