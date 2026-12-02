from math import lcm


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        min_abc = min(a, b, c)
        if min_abc == 1:
            return n

        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)

        def contar_multiplos(x: int) -> int:
            return (
                x // a
                + x // b
                + x // c
                - x // ab
                - x // ac
                - x // bc
                + x // abc
            )

        low = min_abc
        high = n * min_abc

        while low < high:
            mid = (low + high) // 2
            if contar_multiplos(mid) < n:
                low = mid + 1
            else:
                high = mid

        return low