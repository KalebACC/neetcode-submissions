class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()

        left = right = 0
        maxlen = 0

        while right < len(s):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            seen.add(s[right])
            maxlen = max(maxlen, right - left + 1)
            right += 1

        return maxlen
