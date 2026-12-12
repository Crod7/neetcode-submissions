class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        hashmap = {i:[] for i in range(numCourses)}
        result = []
        visited = set()
        cycle = set()

        for course, prereq in prerequisites:
            hashmap[course].append(prereq)

        def dfs(course):
            if course in cycle:
                return False
            if course in visited:
                return True
            
            cycle.add(course)
            for pre in hashmap[course]:
                if dfs(pre) == False:
                    return False
            
            cycle.remove(course)

            visited.add(course)

            result.append(course)
            return True
        
        for course in range(numCourses):
            if dfs(course) == False:
                return []

        return result




        


