class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        # pattern way
        count = 0
        product = 1
        for n in nums:
            if n == 0:
                count+=1
            else:
                product*=n

        if count > 1:
            return [0] * len(nums)

        if count == 1:
            for n in nums: 
                if n == 0:
                    output.append(product)
                else: 
                    output.append(0)

        else:
            for n in nums: 
                if n == 0:
                    output.append(product)
                else: 
                    output.append(int(product/n))

        return output
