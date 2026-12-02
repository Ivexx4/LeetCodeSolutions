class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)

        # Linha base: i == m (s vazio restante)
        prev = [False] * (n + 1)
        prev[n] = True
        for j in range(n - 2, -1, -1):
            if p[j + 1] == "*":
                prev[j] = prev[j + 2]

        # Percorre s de trás para a frente: i = m - 1 ... 0
        for i in range(m - 1, -1, -1):
            curr = [False] * (n + 1)
            si = s[i]

            for j in range(n - 1, -1, -1):
                first_match = p[j] == si or p[j] == "."
                if j + 1 < n and p[j + 1] == "*":
                    curr[j] = curr[j + 2] or (first_match and prev[j])
                else:
                    curr[j] = first_match and prev[j + 1]

            prev = curr

        return prev[0]