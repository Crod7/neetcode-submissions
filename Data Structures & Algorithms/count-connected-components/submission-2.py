class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = set()
        cycle = set()
        conn = {i:[] for i in range(n)}
        result = 0

        for edge1, edge2 in edges:
            conn[edge1].append(edge2)
            conn[edge2].append(edge1)

        def dfs(node):
            if node in visited:
                return False
            visited.add(node)

            for connection in conn[node]:
                dfs(connection)

            return True

        for node in range(n):
            if node not in visited:
                dfs(node)
                result += 1
            
        print(conn)

        
        return result