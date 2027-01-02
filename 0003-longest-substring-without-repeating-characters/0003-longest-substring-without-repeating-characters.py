class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        d1 = set()
        maxi = 0

        for r in range(len(s)):

            # 1. Handle duplicate characters
            while s[r] in d1:
                d1.remove(s[l])
                l+=1


            # 2. Add current character
            d1.add(s[r])

            # 3. Update maximum window length
            maxi = max(maxi,r-l+1)

        return maxi

            





        