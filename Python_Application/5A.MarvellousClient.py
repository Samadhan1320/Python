from MarvellousTools import *
Checkeven = lambda No:(No % 2 == 0)
Increment = lambda no: no + 1

addition = lambda A, B: A + B

def main():
    Data = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    print("Input data:",Data)
    FData = list(filterX(Checkeven, Data))
    print("Data After Filter", FData) # 2, 4, 6, 8
    Mdata = list(mapX(Increment, FData)) 
    print("Data After Map", Mdata) # 3, 5, 7, 9

    Rdata = reduceX(addition, Mdata)
    print("Data After Reduce", Rdata)


if __name__=="__main__":
    main()