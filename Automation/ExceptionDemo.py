def main():
    print("Enter first Number: ")
    No1 = int(input())

    print("Enter Second Number: ")

    No2 = int(input())

    Ans = No1 / No2   # No2 entered 0 --- Zerodivision exception, g -- value exception

    print("Division is:",Ans)


if __name__ == "__main__":
    main()