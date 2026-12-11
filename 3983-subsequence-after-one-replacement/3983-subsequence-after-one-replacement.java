import java.util.Arrays;

class Solution {
    public boolean canMakeSubsequence(String s, String t) {
        int n = s.length();
        int m = t.length();
        if (n > m) {
            return false;
        }

        // pref[i] = menor índice em t onde s[0..i] termina como subsequência (-1 se impossível)
        int[] pref = new int[n];
        Arrays.fill(pref, -1);

        int tp = 0;
        for (int i = 0; i < n; i++) {
            while (tp < m && t.charAt(tp) != s.charAt(i)) {
                tp++;
            }
            if (tp == m) {
                break;
            }
            pref[i] = tp;
            tp++;
        }

        // Já é subsequência sem substituir nenhum caractere
        if (pref[n - 1] != -1) {
            return true;
        }

        // rightStart = menor índice em t de onde começa o casamento de s[idx+1..n-1]
        int rightStart = m;

        for (int idx = n - 1; idx >= 0; idx--) {
            if (idx + 1 < n) {
                if (rightStart == -1) {
                    // Sufixo já falhou para um idx maior
                } else {
                    char need = s.charAt(idx + 1);
                    int r = rightStart - 1;
                    while (r >= 0 && t.charAt(r) != need) {
                        r--;
                    }
                    rightStart = (r >= 0) ? r : -1;
                }
            }

            int leftEnd = (idx == 0) ? -1 : pref[idx - 1];
            boolean leftOk = (idx == 0) || (leftEnd != -1);

            if (leftOk && rightStart != -1 && leftEnd + 1 <= rightStart - 1) {
                return true;
            }
        }

        return false;
    }
}