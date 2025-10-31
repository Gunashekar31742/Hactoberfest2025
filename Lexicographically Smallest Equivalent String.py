class Solution:
    def smallestEquivalentString(self, s1, s2, baseStr):
        parent = list(range(26)) 
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px, py = find(x), find(y)
            if px == py:
                return
            if px < py:
                parent[py] = px
            else:
                parent[px] = py

        for a, b in zip(s1, s2):
            union(ord(a) - 97, ord(b) - 97)

        res = []
        for ch in baseStr:
            smallest = find(ord(ch) - 97)
            res.append(chr(smallest + 97))

        return ''.join(res)
