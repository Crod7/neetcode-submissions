class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preseq = { i: [] for i in range(numCourses)}
        visited = set()

        for crs, pre in prerequisites:
            preseq[crs].append(pre)


        def dfs(crs):
            if crs in visited:
                return False
            if preseq[crs] == []:
                return True
            
            
            visited.add(crs)
            for pre in preseq[crs]:
                if not dfs(pre): return False
            visited.remove(crs)
            preseq[crs] = []

            return True
        
        for crs in preseq:
            if not dfs(crs): return False
        
        return True

    
        