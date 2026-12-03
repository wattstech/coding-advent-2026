waypoints = ["r","o","y","g","b","v"]
my_user_input = input('Enter Input: ')

current_position = 0
total_distance = 0


for character in my_user_input:
    next_position = waypoints.index(character)

    distance = (next_position - current_position)

    if distance < 0:
        distance = distance + 6

    if distance == 0:
        distance = 6

    total_distance += distance

    current_position = next_position


print(total_distance)
