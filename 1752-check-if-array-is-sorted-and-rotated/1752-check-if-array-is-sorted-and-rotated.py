class Solution:
    def check(self, nums: list[int]) -> bool:
        count_drops = 0
        n = len(nums)
        
        for i in range(n):
            # (i + 1) % n handles comparing the last element back to the first element
            if nums[i] > nums[(i + 1) % n]:
                count_drops += 1
                
            # If we ever find more than 1 drop, it's immediately invalid
            if count_drops > 1:
                return False
                
        return True
