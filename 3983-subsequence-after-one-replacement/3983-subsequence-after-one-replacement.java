import java.util.Arrays;

class Solution {
    public boolean canMakeSubsequence(String s, String t) {
        int n = s.length();
        int m = t.length();
        if (n > m) {
            return false;
        }

        // pref[i] = menor índice em t que casa s[0..i]
        int[] pref = new int[n];
        Arrays.fill(pref, -1);
        int j = 0;
        for (int i = 0; i < n; i++) {
            while (j < m && t.charAt(j) != s.charAt(i)) {
                j++;
            }
            if (j == m) {
                break;
            }
            pref[i] = j;
            j++;
        }

        // Já é subsequência sem substituir nenhum caractere
        if (pref[n - 1] != -1) {
            return true;
        }

        // suff[k] = maior índice em t de onde começa o casamento de s[k..n-1]
        int[] suff = new int[n];
        Arrays.fill(suff, -1);
        int r = m - 1;
        for (int k = n - 1; k >= 0; k--) {
            while (r >= 0 && t.charAt(r) != s.charAt(k)) {
                r--;
            }
            if (r < 0) {
                break;
            }
            suff[k] = r;
            r--;
        }

        // Testa substituir exatamente o caractere em idx
        for (int idx = 0; idx < n; idx++) {
            int leftEnd = (idx == 0) ? -1 : pref[idx - 1];
            if (idx > 0 && leftEnd == -1) {
                break;
            }

            int rightStart = (idx == n - 1) ? m : suff[idx + 1];
            if (idx < n - 1 && rightStart == -1) {
                continue;
            }

            int minPos = leftEnd + 1;
            int maxPos = rightStart - 1;
            if (minPos <= maxPos) {
                return true;
            }
        }

        return false;
    }
}