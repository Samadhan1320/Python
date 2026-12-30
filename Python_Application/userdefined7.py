def addition(No1 , No2):
    result = 0
    result = No1 + No2
    return result

def Substraction(No1 , No2):
    result = 0
    result = No1 - No2
    return result

def main():
    value1 = int(input("Enter First Number: "))
    value2 = int(input("Enter second Number: "))

    Ans = addition(value1,value2)
    print("addition is:",Ans)

    Ans = Substraction(value1,value2)
    print("Substraction is:",Ans)

if __name__ == "__main__":
    main()
