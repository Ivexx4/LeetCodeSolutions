class Solution:
    def reverse(self, x: int) -> int:

        INT_MAX = 2**31 - 1   #  2147483647
        INT_MIN = -2**31       # -2147483648
    
        rev = 0
        while x != 0:
            # Truncate toward zero for negative numbers
            pop = int(x % 10) if x > 0 else int(x / 10) * -10 + x
            x = int(x / 10)
        
        # Check positive overflow (MAX ends in 7)
            if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and pop > 7):
                return 0
            min_div_10 = int(INT_MIN / 10)  # -214748364
            if rev < min_div_10 or (rev == min_div_10 and pop < -8):
                return 0
            
            rev = rev * 10 + pop        
        return rev