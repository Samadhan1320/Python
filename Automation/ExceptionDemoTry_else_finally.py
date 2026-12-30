def main():
    Ans = 0
    try:
        print("Enter first Number: ")
        No1 = int(input())

        print("Enter Second Number: ")
        No2 = int(input())
        Ans = No1 / No2

    except ZeroDivisionError:
        print("Unable to divide by Zero")

    except ValueError:
        print("Unable to Divide with non-Integer")

    else:

        print("Division is:",Ans)

    finally:
        print("Inside finally Block")

if __name__ == "__main__":
    main()