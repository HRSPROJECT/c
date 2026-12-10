from collections import deque

locations = ['A', 'B', 'C', 'D']
location_index = {name: idx for idx, name in enumerate(locations)}

adj_matrix = [
    [0, 1, 1, 0],
    [1, 0, 0, 1],
    [1, 0, 0, 1],
    [0, 1, 1, 0],
]

adj_list = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['B', 'C'],
}

def dfs_matrix(start):
    visited = [False] * len(locations)
    result = []
    def dfs(node):
        visited[node] = True
        result.append(locations[node])
        for neighbor in range(len(adj_matrix)):
            if adj_matrix[node][neighbor] == 1 and not visited[neighbor]:
                dfs(neighbor)
    dfs(location_index[start])
    return result

def bfs_list(start):
    visited = {start}
    queue = deque([start])
    result = []
    while queue:
        node = queue.popleft()
        result.append(node)
        for neighbor in adj_list[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return result

def menu():
    print("\n===== Menu =====")
    print("1. DFS")
    print("2. BFS")
    print("3. Exit")

while True:
    menu()
    choice = input("Enter your choice: ").strip()
    if choice == '1':
        print("DFS Traversal (using adjacency matrix):", dfs_matrix('A'))
    elif choice == '2':
        print("BFS Traversal (using adjacency list):", bfs_list('A'))
    elif choice == '3':
        print("Exiting...")
        break
