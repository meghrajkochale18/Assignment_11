def CountDigits(No) :
    return len(str(No))

def main():
    value = int(input("Enter a number : "))

    print(CountDigits(value))
    
if __name__ == "__main__" :
    main()