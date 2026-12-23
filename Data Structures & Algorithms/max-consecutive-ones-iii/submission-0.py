class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        l = 0
        ans = 0
        # So we create a window that contains at max k 0's.
        # We decrement k for each zero until it is negative.
        # Then, shrink from the left side until the window is valid again
        for r in range(len(nums)):
            k -= (1 if nums[r] == 0 else 0)
            while k < 0:
                k += (1 if nums[l] == 0 else 0)
                l += 1
            ans = max(ans, r - l + 1)
        return ans