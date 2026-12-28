class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(set(nums))==len(nums):
            return False
        else:
            return True

# Time complexity: O(n)
# Space complexity: O(n)