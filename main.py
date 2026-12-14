temperature = int(input("Enter today's temperature in Celsius:  "))
if temperature < 20 :
    outfit = "jacket"
    print("It is cold today")
    print("Wear a",outfit)
else:
    outfit = "t-shirt"
    print("it is warm today")
    print("Wear a",outfit)

is_raining = input("is it raining today? (yes/no):")
if is_raining =="yes":
    print("bring an umbrella!")
wind_speed = int(input("Enter the wind speed in km/h: "))
if wind_speed > 30:
    needs_windbreaker = "yes"
    print("It is windy today" )
    print("Wear a windbreaker over your",outfit)
else:
    needs_windbreaker = "no"
    print("It is calm today")
    print("No windbreaker needed over your",outfit)

has_puddles = input("Are there puddles on the ground (yes/no):")
if has_puddles == "yes":
    shoes = "boots"
    print("the ground is wet")
    print("Wear",shoes)
else:
    shoes = "sneakers"
    print("The ground is dry")
    print("Wear",shoes)

print("\n")
print("Weater check complete!")
print("="*10,"Weather outfit picker","="*10)
print("Temperature:",temperature)
print("Outfit Chosen:",outfit)
print("Raining:",is_raining)
print("Windbreaker needed:",needs_windbreaker)
print("Shoes Chosen:",shoes)
print("="*35)