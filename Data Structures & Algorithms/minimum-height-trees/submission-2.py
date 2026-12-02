class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n==1:
            return [0]
        adj=defaultdict(list)
        for n1,n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)
        cnt={}
        leaves=deque()
        for src,nei in adj.items():
            cnt[src]=len(nei)
            if len(nei)==1:
                leaves.append(src)
        while leaves:
            if n<=2:
                return list(leaves)
            for _ in range(len(leaves)):
                node=leaves.popleft()
                n-=1
                for ne in adj[node]:
                    cnt[ne]-=1
                    if cnt[ne]==1:
                        leaves.append(ne)