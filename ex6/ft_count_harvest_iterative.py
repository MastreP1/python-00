def ft_count_harvest_recursive():
    days =  int(input("Days until harvest: "))
    num = int('0');
    while days > num:
        print("Day: ",num)
        num = num + 1
    print("Harvest time!")