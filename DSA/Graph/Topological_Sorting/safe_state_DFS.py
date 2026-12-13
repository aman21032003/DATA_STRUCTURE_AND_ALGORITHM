# in a graph if all path from a node can go to terminal (which have outdegree 0 = no edge out from node )
#  state than its knon as safe state
# find all safe state and return in ashending order
# logic= reverse the graph (make all indegree into outdegreeand all outdegree into indegree)
# reverse adj_list

from collections import deque
from typing import List  # for type hinting only


class Solution:
    # -------- helper DFS ----------
    def dfs(self, current_node, adj_list, vis, path_vis, is_safe):
        vis[current_node] = 1  # mark as visited (gray/black)
        path_vis[current_node] = 1  # mark as on current DFS path (gray)

        # explore every outward edge
        for adjNode in adj_list[current_node]:
            if vis[adjNode] == 0:  # white node
                ans = self.dfs(adjNode, adj_list, vis, path_vis, is_safe)
                if ans == False:  # cycle found deeper
                    return False
            elif path_vis[adjNode] == 1:  # back-edge to gray
                return False  # direct cycle detected

        path_vis[current_node] = 0  # leave path (node turns black)
        is_safe[current_node] = 1  # no cycles via this node → safe
        return True

    # -------- main function ----------
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        V = len(graph)
        vis = [0 for _ in range(V)]  # not processed yet
        path_vis = [0 for _ in range(V)]  # not on current stack
        is_safe = [0 for _ in range(V)]  # 0 = unknown / unsafe

        # launch DFS from every unvisited node
        for i in range(V):
            if vis[i] == 0:
                self.dfs(i, graph, vis, path_vis, is_safe)

        # collect all nodes proven safe
        result = []
        for i in range(V):
            if is_safe[i] == 1:
                result.append(i)
        return result


graph = [[1, 2], [2, 3], [5], [0], [5], []]

obj = Solution()

ans = obj.eventualSafeNodes(graph)

print(ans)

# TC=O(4n+e  ) E=no.of edges      #sort=nlogn
# SC=O(3n)   n==v
