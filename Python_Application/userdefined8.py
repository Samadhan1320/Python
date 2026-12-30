def multiplication(No1,No2):
    Multi = 0
    Multi = No1 * No2
    return Multi

def main():
    value1=int(input("Enter First Value: "))
    value2=int(input("Enter Second Value: "))

    Ans = multiplication(value1,value2)
    print("Multiplication is: ",Ans)

if __name__ == "__main__":
    main()