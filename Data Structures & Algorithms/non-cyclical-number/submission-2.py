class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1:
            cur = 0
            while n > 0:
                digit = n % 10
                cur += digit ** 2
                n = n // 10
            n = cur
            if cur == 1:
                return True
            if cur in seen:
                return False
            seen.add(cur)
        return True