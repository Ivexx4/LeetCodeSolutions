from math import lcm


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)

        def contar_multiplos(x: int) -> int:
            return (
                (x // a)
                + (x // b)
                + (x // c)
                - (x // ab)
                - (x // ac)
                - (x // bc)
                + (x // abc)
            )

        low = 1
        high = n * min(a, b, c)

        while low < high:
            mid = (low + high) // 2
            if contar_multiplos(mid) < n:
                low = mid + 1
            else:
                high = mid

        # Quando low == high, já estamos no menor valor onde contar_multiplos(low) >= n,
        # que corresponde exatamente ao n-ésimo "ugly number" (não é preciso rec2).
        return low