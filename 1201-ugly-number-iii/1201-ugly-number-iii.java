class Solution {
    private static final long LIM = 2_000_000_001L;

    public int nthUglyNumber(int n, int a, int b, int c) {
        long A = a, B = b, C = c;
        long ab = lcm(A, B), ac = lcm(A, C), bc = lcm(B, C);
        long abc = lcm(ab, C);

        long lo = 1;
        long hi = Math.min(2_000_000_000L, n * Math.min(A, Math.min(B, C)));

        while (lo < hi) {
            long mid = (lo + hi) >>> 1;
            long cnt = mid / A + mid / B + mid / C
                     - mid / ab - mid / ac - mid / bc
                     + mid / abc;
            if (cnt >= n) hi = mid;
            else lo = mid + 1;
        }
        return (int) lo;
    }

    private static long gcd(long x, long y) {
        while (y != 0) { long t = x % y; x = y; y = t; }
        return x;
    }

    // lcm com saturação, para evitar overflow (abc pode chegar a ~1e27)
    private static long lcm(long x, long y) {
        long q = x / gcd(x, y);
        return q > LIM / y ? LIM : q * y;
    }
}