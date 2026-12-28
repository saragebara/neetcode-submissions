class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        # split before and after i and mult each side then mult together ?
        # length can be 100k tho............. need memo 
        # store the split sections and reuse them

        before = []
        after = []
        before.append(1)
        after.append(math.prod(nums[1:len(nums)]))
        output.append(before[0]*after[0])

        for i in range(1, len(nums)):
            before.append(int(before[i-1]*nums[i-1]))
            if nums[i] != 0:
                after.append(int(after[i-1]/nums[i]))
            else: 
                after.append(math.prod(nums[i+1:len(nums)]))
            output.append(int(before[i]*after[i]))
            # output.append((math.prod(nums[0:i]) * math.prod(nums[i+1:len(nums)])))

            # output.append(int(output[i-1]*nums[i-1] / nums[i]))

        return output
