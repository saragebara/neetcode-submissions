class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for s in strs:
            encoded.append(str(len(s)) + "*" + s)
        return "".join(encoded)
    
    def decode(self, s: str) -> List[str]:
        decoded = []

        i = 0
        count = 0
        while i < len(s):
            if s[i] == '*':
                n = int(s[i-count: i])
                decoded.append(s[i+1 : i + 1 + n])
                count = 0
                i+=n
            else: 
                count+=1
                
            i+=1

        return decoded
