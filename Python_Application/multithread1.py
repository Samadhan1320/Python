#serial processing, single thread

def Add(A,B):
    Ans = A + B
    print("Addition is: ",Ans)

def sub(A,B):
    Ans = A - B
    print("Substraction is: ",Ans)

def main():

    print("main thread started")

    Add(11,10)
    sub(11,10)


    print("main thread terminated")


if __name__ == "__main__":
    main()