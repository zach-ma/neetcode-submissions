class Solution:
    def countBits(self, n: int) -> List[int]:
        '''my failed soln after hint
        '''
        # if n < 4:
        #     return [0, 1, 1, 2][:n+1]
        # dp = [0] * (n + 1)
        # dp[0], dp[1], dp[2], dp[3] = 0, 1, 1, 2
        # for i in range(4, n + 1):
        #     mult = i//4
        #     dp[i] = 1 + dp[i - mult * 4]
        # return dp
        dp = [0] * (n + 1)
        offset = 1
        for i in range(1, n + 1):
            if offset * 2 == i:
                offset = i
            dp[i] = 1 + dp[i - offset]
        return dp