def Checkeven(No):
    return(No % 2 == 0)

def Increment(no):
    return(no+1)

def addition(A, B):
    return(A+B)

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

#[3, 5, 7, 9]
def reduceX(Task, Elements):
    ret = 0
    for no in Elements:
        ret = Task(ret, no)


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