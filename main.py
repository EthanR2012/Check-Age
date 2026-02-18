age = int(input("Enter the your age: "))
if 10 <= age <= 20:
    print(" You are allowed in my class ")
    print("1.Maths\n")
    print("2.English\n")
    print("3.Geography\n")
    print("4.History\n")
    print("5.Science\n")
    choice = int(input("Which subject? (1-5)"))
    if choice == 1:
        print("You wil be learning maths")
    elif choice == 2:
        print("You wil be learning english")
    elif choice == 3:
        print("You wil be learning geography")
    elif choice == 4:
        print("You wil be learning history")
    elif choice == 5:
        print("You wil be learning science")
    else:
        print("Select 1-5")
else:
    if age < 10:
        print("You are too young")
    elif age > 20:
        print("You are too old")