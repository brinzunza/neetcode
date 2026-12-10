class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        current = 0
        for i in nums:
            current ^= i
        return current