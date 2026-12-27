class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # ok determining anagrams was comparing dicts
        # aim is O(m*n)
        # make dicts for each one and then compare freqs? 
        # or just array cuz index = letter is fine
        # but how to do the comparison efficiently?
        # wait trust let me cook
        # 2D array 
        # values are freqs for each char
        # loop through 
        # ok im not cooking 
        # or maybe like store the num string and compare

        # map should have key being num string,
        # values being each word is a wondrous possibility in python i think
        # so then just output the values of the dict in the end
        map = {}
        
        for i in range (len(strs)):
            abc = [0]*26

            for c in strs[i]:
                abc[ord(c) - ord('a')] += 1
                
            t = tuple(abc) # store num string 
            if t not in map:
                map[t]=[]

            map[t].append(strs[i]) 

        return list(map.values())

