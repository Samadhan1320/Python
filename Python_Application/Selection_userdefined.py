def selection():
    Age = int(input("Enter your age: "))
    if((Age >=70) and (Age <= 100)):
        return "Ticket is 500"
    elif((Age >= 50) and (Age <= 69)):
        return "Ticket is 700"
    elif((Age >= 18) and (Age <= 49)):
        return "Ticket is 1000"
    elif((Age >= 10) and (Age <= 17)):
        return "Ticket is 300"
    else:
        return "Free entry"

print(selection())