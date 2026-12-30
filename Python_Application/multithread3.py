#parllel processing, multi thread

import threading

def Add(A,B):
    Ans = A + B
    print("Addition is: ",Ans)

def sub(A,B):
    Ans = A - B
    print("Substraction is: ",Ans)

def main():

    print("main thread started")

    t1 = threading.Thread(target=Add, args=(11,10,))
    t2 = threading.Thread(target=sub, args=(11,10,))

    t1.start()
    t2.start()

    print("main thread terminated")


if __name__ == "__main__":
    main()