class Solution {
    public int nthUglyNumber(int n, int a, int b, int c) {
        int ab = lcm(a, b), ac = lcm(a, c), bc = lcm(b, c), abc = lcm(ab, c);
        int mn = Math.min(a, Math.min(b, c));
        int lo = 1, hi = n > 2_000_000_000 / mn ? 2_000_000_000 : n * mn;
        while (lo < hi) {
            int m = lo + ((hi - lo) >>> 1);
            if (m / a + m / b + m / c - m / ab - m / ac - m / bc + m / abc >= n) hi = m;
            else lo = m + 1;
        }
        return lo;
    }

    private static int lcm(int x, int y) {
        int p = x, q = y;
        while (q != 0) { int t = p % q; p = q; q = t; }
        int r = x / p;
        return r > 2_000_000_001 / y ? 2_000_000_001 : r * y;
    }
}