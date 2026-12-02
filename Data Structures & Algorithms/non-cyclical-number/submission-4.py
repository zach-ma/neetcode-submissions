class Solution:
    def isHappy(self, n: int) -> bool:
        '''my soln after trail and error
        '''
        # seen = set()
        # while n != 1:
        #     cur = 0
        #     while n > 0:
        #         digit = n % 10
        #         cur += digit ** 2
        #         n = n // 10
        #     n = cur
        #     if cur == 1:
        #         return True
        #     if cur in seen:
        #         return False
        #     seen.add(cur)
        # return True

        '''neet
        '''
        visit = set()

        while n not in visit:
            visit.add(n)
            n = self.sumOfSquares(n)
            if n == 1:
                return True
        return False

    def sumOfSquares(self, n):
        output = 0

        while n:
            digit = n % 10
            digit = digit ** 2
            output += digit
            n = n // 10
        return output