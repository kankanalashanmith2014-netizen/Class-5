print("^"*6,"WELCOME TO THE SWIMMING POOL ENTRY CHECKER","^"*6 and "\n")
weather = input("What is the weather?(Sunny / Rainy / Cloudy)")
age = int(input("What is your age?"))
if (weather == "Sunny") and (age > 6):
    print("Have a nice swim and stay safe!")
    print("You can also go to the deep pool!😁")
elif (weather == "Rainy")and (age > 6):
    print("DO NOT GO,IT IS DANGEROUS AS LIGHTNING MIGHT STRIKE!😨")
elif (weather == "Cloudy")and (age > 6):
    print("It might rain,check the weather forecast" )
    print("You can also go to the deep pool!😁")
else:
    if (weather == "Sunny") and (age < 6):
        y = input("Is there any adult supervising you?(Yes / No)")
        if y == "No":
            print("Tell the lifeguard!")
        else:
            print("Go to the kids pool, the adult pool may be hard for you to stay afloat")
            print("Swim safely!😃")
    elif (weather == "Rainy") and (age < 6):
            y = input("Is there any adult supervising you?(Yes / No)")
            if y == "No":
                print("Tell the lifeguard!")
            else:
                print("Go to the kids pool, the adult pool may be hard for you to stay afloat")
                print("Swim safely!😃")
    elif (weather == "cloudy") and (age < 6):
            y = input("Is there any adult supervising you?(Yes / No)")
            if y == "No":
                print("Tell the lifeguard!")
            else:
                print("Go to the kids pool, the adult pool may be hard for you to stay afloat")
                print("Swim safely!😃")

