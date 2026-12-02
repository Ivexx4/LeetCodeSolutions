from math import lcm


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        nums = sorted((a, b, c))
        u = [nums[0]]
        for x in nums[1:]:
            if all(x % y != 0 for y in u):
                u.append(x)

        if len(u) == 1:
            return n * u[0]

        if len(u) == 2:
            x, y = u
            xy = lcm(x, y)
            period = xy
            cycle_count = (xy // x) + (xy // y) - 1

            def count(val: int) -> int:
                return (val // x) + (val // y) - (val // xy)
        else:
            x, y, z = u
            xy = lcm(x, y)
            xz = lcm(x, z)
            yz = lcm(y, z)
            xyz = lcm(xy, z)
            period = xyz
            cycle_count = (
                (xyz // x)
                + (xyz // y)
                + (xyz // z)
                - (xyz // xy)
                - (xyz // xz)
                - (xyz // yz)
                + 1
            )

            def count(val: int) -> int:
                return (
                    (val // x)
                    + (val // y)
                    + (val // z)
                    - (val // xy)
                    - (val // xz)
                    - (val // yz)
                    + (val // xyz)
                )

        full_cycles, rem = divmod(n, cycle_count)
        if rem == 0:
            return full_cycles * period

        low = u[0]
        high = min(period, rem * u[0])

        while low < high:
            mid = (low + high) >> 1
            if count(mid) < rem:
                low = mid + 1
            else:
                high = mid

        return full_cycles * period + low