import marvellouslist 

def main():
    Data = []
    

    size = int(input("Enter Number of elements:"))

    print("Please enter the elements: ")

    for i in range(size):
        No = int(input( ))
        Data.append(No)

    Answer = marvellouslist.summation(Data)

    print("Summation is :", Answer)

if __name__ =="__main__":
    main()