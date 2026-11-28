class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s))+"#"+s
        return res
    def decode(self, s: str) -> List[str]:
        res,l,i = [],"",0
        while i<len(s):
            c = s[i]
            if c!="#":
                l += c
            else:
                res.append(s[i+1:i+int(l)+1])
                i = i+int(l)
                l = ""
            i+=1
                
        return res