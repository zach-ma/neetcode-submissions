class Solution:
    def numDecodings(self, s: str) -> int:
        '''my failed soln
        '''
        # if s[0] == "0":
        #     return 0
        # dp = [0] * len(s)
        # dp[0] = 1
        # for i in range(1, len(s)):
        #     dp[i] = dp[i - 1]
        #     if s[i] == "0" and s[i - 1] not in ["1", "2"]:
        #         return 0
        #     elif s[i] == "0":
        #         dp[i] = dp[i - 2] if i >= 2 else dp[i - 1]
        #     elif s[i] != "0" and s[i - 1] == "1" or (s[i - 1] == "2" and ord('0') <= ord(s[i]) <= ord('6')):
        #         dp[i] += 1
        # return dp[len(s) - 1]
        '''neet: bottom up dp
        '''
        dp = {len(s) : 1}
        for i in range(len(s) - 1, -1, -1):
            if s[i] == "0":
                dp[i] = 0 # there is NO way to decode if start with 0
            else:
                dp[i] = dp[i + 1]
            if 10 <= int(s[i: i + 2]) <= 26:
                dp[i] += dp[i + 2]
        return dp[0]
        '''neet: top down
        '''
        # dp = {len(s): 1}
        # def dfs(i):
        #     if i in dp:
        #         return dp[i]
        #     if s[i] == "0":
        #         return 0
        #     res = dfs(i + 1)
        #     if 10 <= int(s[i: i + 2]) <= 26:
        #         res += dfs(i + 2)
        #     dp[i] = res
        #     return res
        # return dfs(0)



