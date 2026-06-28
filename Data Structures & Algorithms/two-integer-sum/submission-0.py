class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash = {}
        for i,number in enumerate(nums):
            diff = target - number
            if diff in hash:
                return [hash[diff],i]
            else:
                hash[number]=i
        return []