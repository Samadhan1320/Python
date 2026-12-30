def Display(Name,Marks,Age):
    print("Students Name :",Name)
    print("Students Marks :",Marks)
    print("Students Age :",Age)


def main():
    #Display("Rahul",78.90,34)
    Display(Name="Rahul", Age =34 ,Marks=78.80)     #keyword

    #Display(Age=36, Name="Pooja", 67.40 )  Not allowed as Marks Parameter is not mentioned

if __name__ == "__main__":
    main()