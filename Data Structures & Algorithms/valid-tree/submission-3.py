class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        connections = {i:[] for i in range(n)}
        cycle = set()
        visited = set()
        conns = set()

        for edge, neigh in edges:
            connections[edge].append(neigh)
            connections[neigh].append(edge)

        print(connections)

        def dfs(node, lastNode):
            if node in cycle:
                return False
            
            cycle.add(node)
            visited.add(node)
 
            for x in connections[node]:
                if lastNode != x:
                    if not dfs(x, node): return False
            
            cycle.remove(node)
            return True
        

        for node in connections:
            if not dfs(node, 0): return False
        print(len(edges), n)
        if n == len(visited) and len(edges) == (n - 1):
            return True
        return False

