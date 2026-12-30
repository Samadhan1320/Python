#python3 Demo.py  --h
#python3 Demo.py --u

import sys

def main():
    if(len(sys.argv) == 1):
        print("Unable to proceed")
        print("Use --h for getting help")
        print("Use --u for getting the usage of automation script")
        return

    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("for division enter 2 numbers separated by space")
            print(f"Example : python {sys.argv[0]} 21 7")

        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print(f"Usage : python {sys.argv[0]} 21 7")
            print("First argument: Any integer")
            print("Second argument: Any integer")
            return
        
        else:
            print("Inavalid Flag : use either --h or --u")
            return
    

    if (len(sys.argv) != 3):
        print("Invalid no of arguments")
        return

    print("-"*45)
    print("---Marvellous Automation system-----")
    print("-"*45)

    No1 = int(sys.argv[1])
    No2 = int(sys.argv[2])

    Ans = No1 / No2

    print("Division is:",Ans)

    print("-"*45)
    print("--------Thank You--------")
    print("-"*45)


if __name__ == "__main__":
    main()