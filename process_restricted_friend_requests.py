class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        rank = [0] * n
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        def union(x, y):
            rx = find(x)
            ry = find(y)
            if rx == ry:
                return 
            if rank[rx] < rank[ry]:
                rx, ry = ry, rx
            parent[ry] = rx
            if rank[rx] == rank[ry]:
                rank[rx] += 1
        ans = []
        for u, v in requests:
            ru = find(u)
            rv = find(v)
            if ru == rv:
                ans.append(True)
                continue
            valid = True
            for x, y in restrictions:
                rx = find(x)
                ry = find(y)
                if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                    valid = False
                    break
            if valid:
                union(ru, rv)
                ans.append(True)
            else:
                ans.append(False)
        return ans
