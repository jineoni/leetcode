from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        visited = [0] * numCourses
        graph = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        for a, b in prerequisites:
            graph[a].append(b)
            indegree[b] += 1
        
        queue = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)
                visited[i] = 1
        
        while queue:
            course = queue.popleft()
            for c in graph[course]:
                indegree[c] -= 1
                if indegree[c] == 0:
                    queue.append(c)
                    visited[c] = 1
        
        for i in range(numCourses):
            if visited[i] == 0:
                return False
        return True
        

        
        