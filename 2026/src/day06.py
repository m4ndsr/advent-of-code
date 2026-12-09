from collections import deque
from math import isqrt


def get_input():
    with open("data/day06.txt") as f:
        return [line.strip() for line in f]


def parse_instruction(instruction):
    id, connected_str = instruction.split("-")
    connected_ids = connected_str.split(",")
    return id, connected_ids


def add_connections(nodes, id, connected_ids):
    if id not in nodes:
        nodes[id] = set()
    nodes[id].update(connected_ids)


def find_corners(nodes):
    return [node for node, connections in nodes.items() if len(connections) == 2]


def distances_from(start_node):
    distances = {start_node: 0}
    queue = deque([start_node])
    while queue:
        current = queue.popleft()
        for neighbour in nodes[current]:
            if neighbour not in distances:
                distances[neighbour] = distances[current] + 1
                queue.append(neighbour)
    return distances


def get_corner_distances(corners):
    return [distances_from(corner) for corner in corners]


def find_longest_distance(node, corner_distances):
    return max(distances[node] for distances in corner_distances)


def find_center_node(corner_distances):
    return min(nodes, key=lambda node: find_longest_distance(node, corner_distances))


def build_grid():
    size = isqrt(len(nodes))
    top_left = corner_distances[0]
    top_right, bottom_left = [
        distances
        for corner, distances in zip(corners[1:], corner_distances[1:])
        if top_left[corner] == size - 1
    ]

    grid = [[None] * size for _ in range(size)]
    for node in nodes:
        column = (top_left[node] - top_right[node] + size - 1) // 2
        row = (top_left[node] - bottom_left[node] + size - 1) // 2
        grid[row][column] = node
    return grid


def get_orientations(grid):
    for _ in range(4):
        yield grid
        yield [row[::-1] for row in grid]
        grid = [list(row) for row in zip(*grid[::-1])]


def positions_of(grid):
    positions = {}
    for y, row in enumerate(grid):
        for x, node in enumerate(row):
            positions[node] = (x, y)
    return positions


def find_offset_for(grid, constraints):
    positions = positions_of(grid)
    offset = None
    for node, (target_x, target_y) in constraints.items():
        x, y = positions[str(node)]
        node_offset = (target_x - x, target_y - y)
        if offset is None:
            offset = node_offset
        elif offset != node_offset:
            return None
    return offset


def build_oriented_grid(constraints):
    for grid in get_orientations(build_grid()):
        offset = find_offset_for(grid, constraints)
        if offset is not None:
            dx, dy = offset
            placed_grid = {}
            for node, (x, y) in positions_of(grid).items():
                placed_grid[(x + dx, y + dy)] = node
            return placed_grid
    return None


def find_coords(placed_grid, node):
    node = str(node)
    for coords, value in placed_grid.items():
        if value == node:
            return coords
    return None


data = get_input()
nodes = {}
for instruction in data:
    id, connected_ids = parse_instruction(instruction)
    add_connections(nodes, id, connected_ids)
    for connected_id in connected_ids:
        add_connections(nodes, connected_id, [id])


corners = find_corners(nodes)
corner_distances = get_corner_distances(corners)

# part 1
center = find_center_node(corner_distances)
print(center)

# part 2
constraints = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
oriented_grid = build_oriented_grid(constraints)
print(find_coords(oriented_grid, 2026))
