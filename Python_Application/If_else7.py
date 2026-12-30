CETMarks = int(input("enter CETMarks: "))
AIEEMarks = int(input("enter AIEEMarks: "))

if ((CETMarks >= 150) or (AIEEMarks >= 110)):
    print("Eligible for IIT")
elif ((CETMarks >= 120) or (AIEEMarks >= 90)):
    print("Eligible for NIT")
elif ((CETMarks >= 90) or (AIEEMarks >= 60)):
    print("Eligible for other institutes")
else:
    print("Not eligible for any institute")
