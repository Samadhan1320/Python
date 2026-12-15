from age_ticket import selection

def main():
    Value1 = int(input("Enter your age: "))

    Ticket = selection(Value1)
    print("Ticket is:",Ticket)

if __name__ == "__main__":
    main()
