import math

class Node:
    def __init__(self, x, y, name):
        self.x = x
        self.y = y
        self.name = name

    def __eq__(self, other):
        if not isinstance(other, Node):
            return False
        return self.x == other.x and self.y == other.y
    
    def __hash__(self):
        return hash((self.x, self.y))
    
    def __repr__(self):
        return self.name
    
class State:
    def __init__(self, position, visited_nodes, g, shelter, not_visited, father):
        self.position = position
        self.visited_nodes = frozenset(visited_nodes)
        self.g = g
        self.h = f_heuristic(position, shelter, not_visited)
        self.f = self.g + self.h
        self.father = father

    def __eq__(self, other):
        if not isinstance(other, State):
            return False
        return self.position == other.position and self.visited_nodes == other.visited_nodes
    
    def __hash__(self):
        return hash((self.position, self.visited_nodes))
    
    def __repr__(self):
        return f"(Position: {self.position}, Visited: {set(self.visited_nodes)})"

def euclidean_distance(n1, n2):
    return math.sqrt((n2.x - n1.x)**2 + (n2.y - n1.y)**2)

def f_heuristic(position, shelter, not_visited):
    if not not_visited:
        return euclidean_distance(position, shelter)
    
    closest = min(euclidean_distance(position, n) for n in not_visited)
    furthest = max(euclidean_distance(n, shelter) for n in not_visited)

    return closest + furthest 

p0 = Node(0,0, "p0")
p1 = Node(2,3, "p1")
p2 = Node(6,2, "p2")
p3 = Node(4,7, "p3")
p4 = Node(6,5, "p4")
shelter = Node(9,9, "shelter")

rescue_graph = {
    p0: {p1:10, p2:15},
    p1: {p0:10, p2:8, p3:13},
    p2: {p0:15, p1:8, p4:7},
    p3: {p1:13, shelter:12},
    p4: {p2:7, shelter:11},
    shelter: {p3:12, p4:11}
}