def addition(No1 , No2):
    result = 0
    result = No1 + No2
    return result

def main():
    value1 = int(input("Enter First Number: "))
    value2 = int(input("Enter second Number: "))

    sum = addition(value1,value2)


    print("addition is:",sum)

if __name__ == "__main__":
    main()
