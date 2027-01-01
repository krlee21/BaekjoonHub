import sys
from collections import defaultdict, deque

input = sys.stdin.read
data = input().split()

a, b = map(int, data[:2])
edges = data[2:]

graph = defaultdict(list)
for i in range(0, 2 * b, 2):
    u, v = map(int, edges[i:i+2])
    graph[u].append(v)
    graph[v].append(u)

visited = set()

def bfs(node):
    queue = deque([node])
    while queue:
        current = queue.popleft()
        if current not in visited:
            visited.add(current)
            queue.extend(graph[current])

num_components = 0

for node in range(1, a + 1):
    if node not in visited:
        bfs(node)
        num_components += 1

print(num_components)
