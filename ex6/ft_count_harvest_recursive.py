def ft__helper(days, num):
    if days == num:
        print("Harvest time!")
        return;
    else:
        print("Day: ",num)
    ft__helper(days,num+1)


def ft_count_harvest_recursive():
    days =  int(input("Days until harvest: "))
    ft__helper(days, 0)