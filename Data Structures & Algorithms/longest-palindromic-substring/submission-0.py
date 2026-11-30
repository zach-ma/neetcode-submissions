class Solution:
    def longestPalindrome(self, s: str) -> str:
        '''neet
        '''
        res = ""
        resLen = 0
        for i in range(len(s)):
            # odd length
            l, r = i, i # CRITICAL
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > resLen:
                    res = s[l:r+1]
                    resLen = r - l + 1
                l, r = l - 1, r + 1
            
            # even length
            l, r = i, i + 1 # CRITICAL
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > resLen:
                    res = s[l:r+1]
                    resLen = r - l + 1
                l, r = l - 1, r + 1
        return res
