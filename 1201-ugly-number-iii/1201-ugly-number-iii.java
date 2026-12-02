class Solution {
    private static final long L = 2_000_000_001L;

    public int nthUglyNumber(int n, int a, int b, int c) {
        long ab = lcm(a, b), ac = lcm(a, c), bc = lcm(b, c);
        double abcD = (double) ab / gcd(ab, c) * c;
        long abc = abcD >= L ? L : ab / gcd(ab, c) * c;

        // 1) Estimativa pela densidade
        double d = 1.0 / a + 1.0 / b + 1.0 / c - 1.0 / ab - 1.0 / ac - 1.0 / bc + 1.0 / abcD;
        long x = (long) (n / d);
        if (x < 1) x = 1;
        if (x > 2_000_000_000L) x = 2_000_000_000L;

        // 2) Uma única contagem exata
        long cnt = x / a + x / b + x / c - x / ab - x / ac - x / bc + x / abc;

        // 3) Correção: poucos passos para a frente...
        while (cnt < n) {
            x = Math.min((x / a + 1) * a, Math.min((x / b + 1) * b, (x / c + 1) * c));
            cnt++;
        }
        // ...ou para trás
        long y = Math.max(x / a * a, Math.max(x / b * b, x / c * c));
        while (cnt > n) {
            long z = y - 1;
            y = Math.max(z / a * a, Math.max(z / b * b, z / c * c));
            cnt--;
        }
        return (int) y;
    }

    private static long gcd(long x, long y) {
        while (y != 0) { long t = x % y; x = y; y = t; }
        return x;
    }

    private static long lcm(long x, long y) { return x / gcd(x, y) * y; }
}