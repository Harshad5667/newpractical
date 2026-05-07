def dfs(graph,node,visited):
if node not in graph:
print(node,end="")
visited.add(node)

for neighbor in graph[node]:
dfs(graph,neigbor,visited)

graph={
'A':['B','C'],
'B':['A','D'],
'C':['A','F'],
'D':['B'],
'E':['B','F'],
'F':['C','E']
}
visited=set()
print("dfs")
dfs(graph,'A',visited)



