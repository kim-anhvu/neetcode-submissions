class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 0:
            return 0
        
        if len(s) == 1:
            return 1
        
        left = 0
        right = left + 1
        existingLetters = set()
        longestSubstring = 0

        while(left < len(s) and right < len(s)):
            if s[left] not in existingLetters:
                existingLetters.add(s[left]) 

            if s[right] not in existingLetters:
                existingLetters.add(s[right])
                right += 1
            else:
                # print("right", right)
                # print("left", left)
                longestSubstring = max(longestSubstring, right - left)
                left += 1
                right = max(left + 1, right)
                existingLetters.remove(s[left - 1])
           
        return max(right - left, longestSubstring)

# wkew
        # 0, 1, 2, 3, 4