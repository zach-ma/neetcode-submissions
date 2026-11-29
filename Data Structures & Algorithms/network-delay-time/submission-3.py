class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = {i : [] for i in range(1, n + 1)} # node : list of next nodes + time
        for u, v, t in times:
            adjList[u].append([v, t])
        
        def bfs(source):
            visit = set()
            time = -1
            q = deque([[source, 0]])
            while q:
                for i in range(len(q)):
                    nxt, delay = q.popleft()
                    
                    # CRITICAL:
                    if nxt in visit: continue
                    
                    delay -= 1
                    if delay <= 0:
                        visit.add(nxt)
                        for nei, nei_delay in adjList[nxt]:
                            if nei not in visit:
                                q.append([nei, nei_delay])
                    else:
                        q.append([nxt, delay])
                time += 1
                if len(visit) == n:
                    return time
            return -1

        return bfs(k)


