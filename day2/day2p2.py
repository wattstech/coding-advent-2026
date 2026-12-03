waypoints = ["r","o","y","g","b","v"]
my_user_input = input('Enter Input: ')


def calculate(user_input):
    current_position = 0
    total_distance = 0
    
    for character in user_input:
        next_position = waypoints.index(character)
        distance = (next_position - current_position)

        if distance < 0:
            distance = distance + 6

        if distance == 0:
            distance = 6

        total_distance += distance
        current_position = next_position


    return total_distance

def sorter(user_input):
    remaining_items = list(user_input)
    temp_list = []

    while remaining_items:
        if "r" in remaining_items:
            temp_list.append("r")
            remaining_items.remove("r")
        else: 
            highest = max(remaining_items, key=waypoints.index)
            temp_list.append(highest)
            remaining_items.remove(highest)

    return calculate(temp_list)

sorted_input = sorter(my_user_input)

print(sorted_input)
