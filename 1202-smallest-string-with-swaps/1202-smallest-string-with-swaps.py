from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        
        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])  # Path compression
            return parent[x]
        
        def union(x: int, y: int) -> None:
            root_x, root_y = find(x), find(y)
            if root_x != root_y:
                parent[root_y] = root_x
        
        # 1. Union connected indices
        for a, b in pairs:
            union(a, b)
            
        # 2. Group indices by their connected component root
        components = defaultdict(list)
        for i in range(n):
            components[find(i)].append(i)
            
        # 3. Sort characters within each component and place them back
        res = list(s)
        for indices in components.values():
            chars = sorted(res[i] for i in indices)
            for idx, char in zip(indices, chars):
                res[idx] = char
                
        return "".join(res)