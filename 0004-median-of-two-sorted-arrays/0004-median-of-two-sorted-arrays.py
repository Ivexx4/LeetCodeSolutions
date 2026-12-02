from typing import List

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
            
        m, n = len(nums1), len(nums2)
        left, right = 0, m
        half_len = (m + n + 1) >> 1
        INF = 10**7
        NEG_INF = -10**7
        
        while left <= right:
            i = (left + right) >> 1
            j = half_len - i
            
            left1 = nums1[i - 1] if i > 0 else NEG_INF
            right1 = nums1[i] if i < m else INF
            left2 = nums2[j - 1] if j > 0 else NEG_INF
            right2 = nums2[j] if j < n else INF
            
            if left1 <= right2 and left2 <= right1:
                max_left = left1 if left1 > left2 else left2
                if (m + n) & 1:
                    return float(max_left)
                min_right = right1 if right1 < right2 else right2
                return (max_left + min_right) / 2.0
            elif left1 > right2:
                right = i - 1
            else:
                left = i + 1