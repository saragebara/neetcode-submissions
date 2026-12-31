class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # each el is + 1 last el
        # O(n)

        # nums[] can be 100,000 long
        # num -10^9 <-> 10^9

        # binary string and regex? index in order wait no neg # exist
        # logically there are few start numbers in examples like
        # ignore the ones who are solo
        # ignore the ones who have n - 1 in them before
        # set efficient for that
        # but then won't i need a double loop
        # but maybe ignoring is enough 
        # it is not in fact enough it's too inefficient
        
        hi = set(nums)
        seen = set()
        m = 0
        length = 0

        for num in nums:
            length = 1

            if num in seen:
                continue

            if num - 1 in hi:
                continue
            
            if num + 1 in hi:
                seen.add(num)
                while (num + 1 in hi):
                    length +=1
                    num+=1
                    seen.add(num)

            m = max(m, length)

        return m 
                



        
