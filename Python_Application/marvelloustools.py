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