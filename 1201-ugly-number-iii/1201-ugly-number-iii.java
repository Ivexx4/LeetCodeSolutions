class Solution {
    public int nthUglyNumber(int n, int a, int b, int c) {
        long ab = lcm(a, b), ac = lcm(a, c), bc = lcm(b, c), abc = lcm(ab, c);
        long lo = 1;
        long hi = Math.min(2_000_000_000L, (long) n * Math.min(a, Math.min(b, c)));
        while (lo < hi) {
            long m = (lo + hi) >>> 1;
            if (m / a + m / b + m / c - m / ab - m / ac - m / bc + m / abc >= n) hi = m;
            else lo = m + 1;
        }
        return (int) lo;
    }

    private static long lcm(long x, long y) {
        long p = x, q = y;
        while (q != 0) { long t = p % q; p = q; q = t; }
        long r = x / p;
        return r > 2_000_000_001L / y ? 2_000_000_001L : r * y;
    }
}