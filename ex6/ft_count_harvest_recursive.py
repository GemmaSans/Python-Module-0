def ft_count_harvest_recursive():
    harvest = input("Days until harvest: ")
    ft_print_days(1, int(harvest))
    print("Harvest time!")


def ft_print_days(day: int, harvest: int):
    print("Day", day)
    if (day < harvest):
        ft_print_days(day + 1, harvest)
