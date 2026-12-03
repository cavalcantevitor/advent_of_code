with open("2026/day_02/input.txt") as file:
    data = file.read()

pattern = ["r", "o", "y", "g", "b", "v"]
new_path = ""
waypoint_map = {
    "r": [],
    "o": [],
    "y": [],
    "g": [],
    "b": [],
    "v": []
}

for index, waypoint in enumerate(data):
    waypoint_map[waypoint].append(index)
# print(waypoint_map)

# {key: value for item in iterable}
waypoint_map = {k: v for k, v in waypoint_map.items() if len(v) > 0}
# print(waypoint_map)

pattern_for_organization = [i for i in waypoint_map.keys() if i in waypoint_map.keys()]

next_waypoint = data[0]
next_waypoint_position = pattern_for_organization.index(next_waypoint)
for waypoint in data:

    # print(waypoint_map[waypoint])
    if waypoint in new_path:
        continue
    elif waypoint == pattern_for_organization[next_waypoint_position]:
        for index in waypoint_map[waypoint]:
            new_path += data[index]
            # print(new_path)
            next_waypoint_position = pattern_for_organization.index(waypoint) - 1

print(new_path)

def calculate_distance(previous: int, next: int):
    distance = abs(previous - next)
    return distance

previous_waypoint = data[0]
distance_travelled = 0
for new_waypoint in new_path:

    # Calculate distance between the two points
    distance = calculate_distance(pattern.index(previous_waypoint), pattern.index(new_waypoint))

    # Sum the distance travelled
    if distance == 0:
        distance_travelled += 6
    else:
        distance_travelled += distance

    # Reset previous waypoint to current position for next iteration
    previous_waypoint = new_waypoint

    # Reorganize pattern to the new pattern
    new_pattern = pattern[pattern.index(new_waypoint):]
    new_pattern = new_pattern + pattern[:pattern.index(new_waypoint)]
    pattern = new_pattern

print(distance_travelled)