class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(nums)):
            needed = target - nums[i]
            if needed in seen:
                j = seen[needed]
                return [j, i]
            seen[nums[i]] = i
        return []