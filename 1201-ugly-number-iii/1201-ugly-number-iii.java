class Solution {
    private static final long LIMIT = 2_000_000_001L;

    public int nthUglyNumber(int n, int a, int b, int c) {
        long la = a, lb = b, lc = c;
        long ab = lcm(la, lb);
        long ac = lcm(la, lc);
        long bc = lcm(lb, lc);
        long abc = lcm(ab, lc);

        long q = 0;
        long r = n;

        if (abc < LIMIT) {
            long k = abc / la + abc / lb + abc / lc - abc / ab - abc / ac - abc / bc + 1;
            q = n / k;
            r = n % k;
            if (r == 0) {
                return (int) (q * abc);
            }
        }

        long low = Math.min(la, Math.min(lb, lc));
        long high = Math.min(abc, r * low);

        while (low < high) {
            long mid = (low + high) >>> 1;
            long count = mid / la + mid / lb + mid / lc
                       - mid / ab - mid / ac - mid / bc
                       + mid / abc;
            if (count < r) {
                low = mid + 1;
            } else {
                high = mid;
            }
        }

        return (int) (q * abc + low);
    }

    private long gcd(long x, long y) {
        while (y != 0) {
            long t = x % y;
            x = y;
            y = t;
        }
        return x;
    }

    private long lcm(long x, long y) {
        if (x >= LIMIT || y >= LIMIT) {
            return LIMIT;
        }
        long g = gcd(x, y);
        long div = x / g;
        if (div > LIMIT / y) {
            return LIMIT;
        }
        return div * y;
    }
}