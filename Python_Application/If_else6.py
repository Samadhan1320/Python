Marks = int(input("Enter Marks: "))

if ((Marks >= 75) and (Marks <= 100)):
    print("Distinction with Marks: ",Marks)
elif((Marks >= 60)and (Marks <= 74)):
    print("First Class with Marks:",Marks)
elif((Marks >=40) and (Marks <= 59)):
    print("Second Class with Marks:",Marks)
else:
    print("Fail with Marks:",Marks)