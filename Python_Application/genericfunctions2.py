def addition(No1, No2):
    Result = None       #local variable
    Result = No1 + No2
    return Result

def main():
    Ans = addition(10, 11)
    print(Ans)

    Ans = addition("Jay", "Ganesh")
    print(Ans)

    Ans = addition(10.2, 10.3)
    print(Ans)

if __name__ == "__main__":
    main()