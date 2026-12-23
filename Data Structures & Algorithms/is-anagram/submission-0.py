class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        f={}
        if len(s)!=len(t):
            return False
        for ch in s:
            f[ch]=f.get(ch,0)+1
        d={}
        for ch in t:
            d[ch]=d.get(ch,0)+1
        for w in s:
            if f[w]!=d.get(w,0):
                return False
        return True
