Data = (10,20,30,40)   #list mutable, tuple is immutable. #dpends usage --for permanent use tuple

print(Data)

Data[0] = 11       #Error
Data[2] = 14       #Error 
Data.append(50)    # TypeError: 'tuple' object does not support item assignment i.e not able to add and/or change
print(Data)