print("====================================")
print("    Welcome to Holiday Planner!     ")
print("====================================")
print()
 
print("Step 1: Pick your holiday type")
print("  1 - Beach Holiday")
print("  2 - Mountain Holiday")
print()

try:
    choice = int(input("Enter 1 or 2: "))
    print()
    
    if choice == 1:
        print("Step 2: Pick your beach activity")
        print("  1 - Swimming")
        print("  2 - Sandcastle Building")
        print()
    
        beach_activity = int(input("Enter 1 or 2: "))
        print()
    
        if beach_activity == 1:
            print("You picked  : Swimming")
            print("Best time   : Morning")
            print("Remember    : Carry sunscreen and water")
            print()
            print("=================================")
            print("   Your holiday plan is ready!   ")
            print("         Enjoy your trip!        ")
            print("=================================")
        elif beach_activity == 2:
            print("You picked  : Sandcastle Building")
            print("Best time   : Evening")
            print("Remember    : Carry a bucket and spade")
            print()
            print("=================================")
            print("   Your holiday plan is ready!   ")
            print("         Enjoy your trip!        ")
            print("=================================")
        else:
            print("That was not a valid choice.")
            print("Please enter 1 for Swimming or 2 for Sandcastle Building.")
    
    elif choice == 2:
        print("Step 2: Pick your mountain activity")
        print("  1 - Hiking")
        print("  2 - Camping")
        print()
    
        mountain_activity = int(input("Enter 1 or 2: "))
        print()
    
        if mountain_activity == 1:
            print("You picked  : Hiking")
            print("Best for    : Exploring trails")
            print("Remember    : Wear comfortable shoes")
            print()
            print("=================================")
            print("   Your holiday plan is ready!   ")
            print("         Enjoy your trip!        ")
            print("=================================")
        elif mountain_activity == 2:
            print("You picked  : Camping")
            print("Best for    : Staying close to nature")
            print("Remember    : Carry a tent and flashlight")
            print()
            print("=================================")
            print("   Your holiday plan is ready!   ")
            print("         Enjoy your trip!        ")
            print("=================================")
        else:
            print("That was not a valid choice.")
            print("Please enter 1 for Hiking or 2 for Camping.")
    
    else:
        print("That was not a valid choice.")
        print("Please enter 1 for Beach Holiday or 2 for Mountain Holiday.")

except ValueError:
    print("\nInvalid input. Please enter a number (1 or 2).")