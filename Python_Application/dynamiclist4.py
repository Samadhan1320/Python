def summation(values):
    Sum = 0
    
    for x in values:
            Sum = Sum + x
    
    print("Summation is: ", Sum)


def main():
    Data = []
    

    size = int(input("Enter Number of elements:"))

    print("Please enter the elements: ")

    for i in range(size):
        No = int(input( ))
        Data.append(No)

    summation(Data)

if __name__ =="__main__":
    main()