from math import lcm
from random import choice
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def rec(low: int, high: int) -> int:
            if low == high:
                def rec2(m):
                    if self.contar_multiplos(m,a,b,c)==self.contar_multiplos(m-1,a,b,c):
                        return rec2(m-1)
                    else:
                        return(m)
                return rec2(low)        
            mid = (low + high) // 2
            if self.contar_multiplos(mid, a, b, c) < n:
                return rec(mid + 1, high)
            else:
                return rec(low, mid)

        return rec(1, n * min(a, b, c))    

    def contar_multiplos(self,n, a, b, c):
        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)
        return (n // a) + (n // b) + (n // c) - (n // ab) - (n // ac) - (n // bc) + (n // abc)