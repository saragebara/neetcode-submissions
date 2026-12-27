class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # ret answer w smaller index first
        # guaranteed only ONE answer
        # need to check that i != j     :   D and remember rule #1
        # map to keep track ? key = num, value = index

        map = {}

        for i in range (len(nums)):
            t = target - nums[i]
            if t in map:
                return [map[t],i]
            map[nums[i]] = i
            # if t in nums and nums.index(t)!= i:
            #     return [i, nums.index(t)]

            