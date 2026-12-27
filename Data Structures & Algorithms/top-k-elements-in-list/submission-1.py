class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # O(n)

        map = {}

        for num in nums:
            if num not in map:
                map[num] = 1
                continue
            map[num] += 1

        # note: This is Bad this is ref to the SAME list
        # b = [[]] * (len(nums) + 1)
        b = [[] for i in range(len(nums) + 1)]

        for num in map:
            b[map[num]].append(num)

        result = []
        for i in range(len(b)-1, 0, -1):
            for num in b[i]:
                result.append(num)

        return result[:k]
