class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        if n <= 1:
            return n

        # Guarda last_index + 1; 0 significa que ainda não apareceu
        last_pos = [0] * 128
        left = 0
        max_len = 0

        for right, ch in enumerate(s):
            idx = ord(ch)
            prev = last_pos[idx]
            if prev > left:
                left = prev
            last_pos[idx] = right + 1

            curr_len = right - left + 1
            if curr_len > max_len:
                max_len = curr_len

        return max_len