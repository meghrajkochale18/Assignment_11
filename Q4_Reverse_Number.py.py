def Reverse(No):
    a = ""

    for i in str(No) :
        a = i + a
    
    return(int(a))

def main():
    value = int(input("Enter a number : "))

    print("After Reversing :", Reverse(value))

if __name__ == "__main__":
    main()