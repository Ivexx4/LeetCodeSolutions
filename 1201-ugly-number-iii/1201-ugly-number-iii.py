from math import lcm


class Solution:
    def nthUglyNumber(self, n, a, b, c):
        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)

        k = abc // a + abc // b + abc // c - abc // ab - abc // ac - abc // bc + 1
        q, r = divmod(n, k)
        if r == 0:
            return q * abc

        low = min(a, b, c)
        high = min(abc, r * low)

        while low < high:
            mid = (low + high) >> 1
            if (mid // a + mid // b + mid // c - mid // ab - mid // ac - mid // bc + mid // abc) < r:
                low = mid + 1
            else:
                high = mid

        return q * abc + low