from arithmatic import *

def main():
    value1 = int(input("Enter first number: "))
    value2 = int(input("Enter second number: "))

    Ans = addition(value1, value2)
    print("The answere is ", Ans)

    ans2 = Substraction(value1, value2)
    print("The answere is ", ans2)

    ans3 = multiplication(value1, value2)
    print("The answere is ", ans3)

    ans4 = division(value1, value2)
    print("The answere is ", ans4)

if __name__ == "__main__":
    main()