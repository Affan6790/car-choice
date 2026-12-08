print("=====================================")
print("     Welcome to Ride Builder!        ")
print("=====================================")
print("")

print("Step 1: Pick your Vehicle")
print(" 1 - Bike")
print(" 2 - Car")
print("")

choice= int(input("Enter 1 or 2: "))
print("")

if choice== 1:
    print("Step 2: Pick your Bike type")
    print(" 1 - Scooty")
    print(" 2 - Mountain Bike")
    print("")

    bike_type=int(input("Enter 1 or 2: "))
    print("")

    if bike_type== 1:
        print("You Picked : Scooty")
        print("Top Speed : 80 km/h")
        print("Best for : City Roads")
    else:
        print("You Picked : Mountain Bike")
        print("Top Speed : 40 km/h")
        print("Best for : off-road trails")  
elif choice==2:  
    print("Step 2: Pick your Car type")
    print(" 1 - Sedan")
    print(" 2 - SUV")
    print("")
    
    car_type=int(input("Enter 1 or 2: "))
    print("")
    
    if car_type== 1:
            print("You Picked : Sedan")
            print("Seats : 5 Passengers")
            print("Best for : Family Trips")
    else:
            print("You Picked : SUV")
            print("Seats : 7 Passengers")
            print("Best for : off-road adventures") 
else: 
     print("That was not a valid choice")
     print("Please enter 1 for bike or 2 for car.")

print()
print("=====================================")
print("     Your Custom Ride Is Ready!        ")
print("     Enter the Journey!        ")
print("=====================================")

      