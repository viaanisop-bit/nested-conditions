print("=======================")
print(".  welcome to ride")
print("=======================")
print()

print("step 1: pick your vehicle")
print(" 1- car")
print(" 2 - bike")
print()

choice = int(input("Enter 1 or 2: "))
print()

if choice == 2:
    print("step 2: pick your biike type")
    print(" 1 - scooty")
    print(" 2 - mountain bike")
    print()

    bike_type = int(input("enter 1 or 2: "))
    print()

    if bike_type == 1:
        print(" you picked  : scooty")
        print(" top speed : 80 km/h")
        print(" best for : city rides")

    else:
        print(" you picked : mountain bike")
        print(" top speed : 40 km/h") 
        print(" best for : off road trails")

elif choice == 1:
    print("step 2 : pick your car ") 
    print(" 1 - suv")
    print(" 2 - sedan")
    print()

    car_type = int(input("enter 1 or 2 :"))
    print()

    if car_type == 1:
        print("you picked : suv")
        print(" seats : 7")
        print("best for : off-road adventure")
    else: 
        print("you picked : sedan")
        print(" seats : 5. ")
        print("best for : city travels")


print("that was not a valid choice")
print("please enter 1 for bike or 2 for car")

print()
print("========================")
print(" your custom ride is ready ")
print("enjoy your journey")
print("========================")