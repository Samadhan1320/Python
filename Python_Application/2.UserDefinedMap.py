def Checkeven(No):
    return(No % 2 == 0)

def Increment(no):
    return(no+1)

def filterX(Task, Elements):
    result = []
    
    for no in Elements:
        Ret = Task(no)
       # if Ret:
        if (Ret == True):
            result.append(no)
    
    return result

def mapX(Task, Elements):
    result = []
    
    for no in Elements:
        Ret = Task(no) #result.append(Task(no))
        result.append(Ret)
    
    return result


def main():
    Data = [1, 2, 3, 4, 5, 6]
    print("Input data:",Data)
    FData = list(filterX(Checkeven, Data))
    print("Data After Filter", FData)
    Mdata = list(map(Increment, FData))
    print("Data After Map", Mdata)


if __name__=="__main__":
    main()