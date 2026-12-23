def ft_water_reminder():
    remind = int(input("Days since last watering: "))
    if remind > 2:
        print("Water the plants!")
    else :
        print("Plants are fine")