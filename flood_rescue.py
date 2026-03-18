import math, heapq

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
        self.not_visited = frozenset(not_visited)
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
    
def astar(graph, initial_node, shelter):
    all_nodes = set(graph.keys())

    not_visited = set()
    to_be_visited = [] #min_heap
    counter = 0
    
    for node in graph:
        if node != initial_node:
            not_visited.add(node)

    initial_state = State(initial_node, frozenset([initial_node]), 0, shelter, frozenset(not_visited), father=None)
    analyzed_states = {initial_state}
    heapq.heappush(to_be_visited, (initial_state.f, counter, initial_state))
    counter += 1
        

    while to_be_visited:
        f_current, _, current_state = heapq.heappop(to_be_visited)

        if current_state.position == shelter and current_state.visited_nodes == all_nodes:
            path = []
            aux = current_state
            while(aux is not None):
                path.append(aux.position.name)
                aux = aux.father
            return path[::-1]
        
        for neighbour, cost in graph[current_state.position].items():
            new_visited = set(current_state.visited_nodes)
            new_visited.add(neighbour)
            new_not_visited = set(current_state.not_visited)
            new_not_visited.discard(neighbour)

            new_state = State(neighbour, frozenset(new_visited), current_state.g + cost, shelter, frozenset(new_not_visited), current_state)

            if new_state not in analyzed_states:
                heapq.heappush(to_be_visited, (new_state.f, counter, new_state))
                analyzed_states.add(new_state)
                counter+=1
    return False
        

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

print(astar(rescue_graph,p0,shelter))