class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Instantly thinking length is sum to do with two pointers.
        # Sliding windows more because it needs to be consecutive.
        # So if I create a sliding window, create a set and add each
        # Letter to the set. If already in set, remove leftmost val
        # from set, move l += 1, add right value.
        charSet = set()
        l = 0
        ans = 0

        for r in range(len(s)):
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1
            charSet.add(s[r])
            ans = max(ans, r - l + 1)
        return ans