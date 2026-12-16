class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # create a hashmap and insert everything
        seen = {}
        for i, x in enumerate(nums):
            need = target - x
            if need in seen:
                return [seen[need], i]
            seen[x] = i