from secrets import choice


print("select your ride \n 1. bike \n 2.car " )
ride = int(input("enter your choice: "))

if ride == 1:
    print("which type of bike do you want to ride \n 1. sports bike \n 2. cruiser bike")
    bike_type = int(input("enter your choice: "))

    if bike_type == 1:
        print("you have selected sports bike")
    else :
        print("you have selected cruiser bike")

elif ride == 2  :
    print("which type of car do you want to ride \n 1. sedan \n 2. suv")
    car_type = int(input("enter your choice: "))


    if car_type == 1:
        print("you have selected sedan")
    else :
        print("you have selected suv")

else : 
    print("invalid choice")   

