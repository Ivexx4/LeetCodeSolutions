class Solution:
    def maxPointsInsideSquare(self, points: list[list[int]], s: str) -> int:
        # Track the smallest and second-smallest distance for each tag ('a' - 'z')
        min1 = [float('inf')] * 26
        min2 = float('inf')

        for (x, y), ch in zip(points, s):
            d = max(abs(x), abs(y))
            idx = ord(ch) - ord('a')
            if d < min1[idx]:
                min2 = min(min2, min1[idx])
                min1[idx] = d
            else:
                min2 = min(min2, d)

        return sum(1 for d in min1 if d < min2)