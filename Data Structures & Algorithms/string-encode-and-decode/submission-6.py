# for giggles
class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []
        if len(strs) == 0:
            return '😿'
        for s in strs:
            encoded.append(s + '🐱')
        
        
        return "".join(encoded)[:-1]
    
    def decode(self, s: str) -> List[str]:
        if s == '😿':
            return []
        return s.split('🐱')
