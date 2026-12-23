def ft_count_harvest_recursive():
    days =  int(input("Days until harvest: "))
    num = int('0');
    while num != days:
        print("Day: ",num + 1)
        num = num + 1
    if num == days:
        print("Harvest time!")