class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        # unsorted array nums
        # smallest pos int not in nums?
        # 100K array length
        # -(2^31) <= nums[i] <= ((2^31)-1)

        s = set(nums)
        
        if 1 not in s:
            return 1

        n = 2

        while n in s:
            n+=1
        
        return n
        