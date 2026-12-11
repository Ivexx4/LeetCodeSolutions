class Solution {
    public boolean canMakeSubsequence(String s, String t) {
        int n = s.length();
        int m = t.length();

        // firstMatch[i] = menor índice j em t tal que s[0..i] é subsequência de t[0..j]
        int[] firstMatch = new int[n];
        int j = 0;
        for (int i = 0; i < n; i++) {
            while (j < m && t.charAt(j) != s.charAt(i)) {
                j++;
            }
            if (j == m) {
                firstMatch[i] = -1;
            } else {
                firstMatch[i] = j;
                j++;
            }
        }

        // Já é subsequência sem alterações
        if (firstMatch[n - 1] != -1) {
            return true;
        }

        // lastStart[i] = maior índice j em t onde s[i..n-1] pode começar a casar
        int[] lastStart = new int[n];
        j = m - 1;
        for (int i = n - 1; i >= 0; i--) {
            while (j >= 0 && t.charAt(j) != s.charAt(i)) {
                j--;
            }
            if (j < 0) {
                lastStart[i] = -1;
            } else {
                lastStart[i] = j;
                j--;
            }
        }

        // Testar alterar exatamente o índice idx em s
        for (int idx = 0; idx < n; idx++) {
            int leftEnd = (idx == 0) ? -1 : firstMatch[idx - 1];
            int rightStart = (idx == n - 1) ? m : lastStart[idx + 1];

            boolean leftOk = (idx == 0) || (leftEnd != -1);
            boolean rightOk = (idx == n - 1) || (rightStart != -1);

            if (leftOk && rightOk && (leftEnd + 1 < rightStart)) {
                return true;
            }
        }

        return false;
    }
}