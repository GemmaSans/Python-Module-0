def ft_water_reminder():
    waterless = input("Days since last watering: ")
    if int(waterless) > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
