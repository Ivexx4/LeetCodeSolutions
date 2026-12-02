class Solution {
    private static final long L = 2_000_000_001L;

    public int nthUglyNumber(int n, int a, int b, int c) {
        long ab = lcm(a, b), ac = lcm(a, c), bc = lcm(b, c), abc = lcm(ab, c);

        // 1) Reduzir n ao período abc (quando cabe)
        long q = 0, r = n;
        if (abc < L) {
            long k = abc / a + abc / b + abc / c - abc / ab - abc / ac - abc / bc + 1;
            q = n / k;
            r = n % k;
            if (r == 0) return (int) (q * abc);
        }

        // 2) Limites apertados para o r-ésimo elemento
        long t = r * Math.min(a, Math.min(b, c));   // hi: r múltiplos do menor
        long lo = (t + 2) / 3;                       // lo: cnt(x) <= 3x/min  =>  x >= r*min/3
        long hi = Math.min(abc, t);

        while (lo < hi) {
            long m = (lo + hi) >>> 1;
            if (m / a + m / b + m / c - m / ab - m / ac - m / bc + m / abc >= r) hi = m;
            else lo = m + 1;
        }
        return (int) (q * abc + lo);
    }

    private static long lcm(long x, long y) {
        long p = x, q = y;
        while (q != 0) { long t = p % q; p = q; q = t; }
        long r = x / p;
        return r > L / y ? L : r * y;
    }
}