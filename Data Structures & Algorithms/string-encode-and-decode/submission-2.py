class Solution:
    # initial naive thought is just join with markers between strings
    # marker could be part of the string
    # length fixes that
    # the question itself gives the answer? huh

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for s in strs:
            encoded.append(str(len(s)) + "*" + s)
        return "".join(encoded)
    
    def decode(self, s: str) -> List[str]:
        decoded = []

        # check if digit & if next char is the delim?
        # this doesn't seem to cover every edge case
        # strs[i] is ASCII
        # wait i can cheese this with an emoji but i wont
        # .append(str[current index : index + num]) 
        # skip char
        # numbers can be more than one character LOL
        i = 0
        count = 0
        while i < len(s):
            count+=1
            if s[i] == '*':
                n = int(s[i-count + 1 : i])
                decoded.append(s[i+1 : i + 1 + n])
                count = 0
                i+=n
            i+=1
        # for i, c in enumerate(s):
        #     if c.isdigit() and i + 1 < len(s) and s[i+1] == '*':
        #         decoded.append(s[i+2:i+2+int(c)])
        #         i = i + 2 + int(c)

        return decoded
