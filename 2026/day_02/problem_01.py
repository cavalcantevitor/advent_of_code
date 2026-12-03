# Read input
with open('2026/day_02/input.txt') as file:
    data = file.read()

pattern = ["r", "o", "y", "g", "b", "v"]

def calculate_distance(previous: int, next: int):
    distance = abs(previous - next)
    return distance

previous_waypoint = "r"
distance_travelled = 0
for next_waypoint in data:

    # Calculate distance between the two points
    distance = calculate_distance(pattern.index(previous_waypoint), pattern.index(next_waypoint))

    # Sum the distance travelled
    if distance == 0:
        distance_travelled += 6
    else:
        distance_travelled += distance

    # Reset previous waypoint to current position for next iteration
    previous_waypoint = next_waypoint

    # Reorganize pattern to the new pattern
    new_pattern = pattern[pattern.index(next_waypoint):]
    new_pattern = new_pattern + pattern[:pattern.index(next_waypoint)]
    pattern = new_pattern

print(distance_travelled)