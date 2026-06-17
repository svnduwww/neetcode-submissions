class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False

        counts={}
        countt={}

        for i in range (len(s)):
            counts[s[i]]=1+counts.get(s[i],0)
            countt[t[i]]=1+countt.get(t[i],0)
        for e in counts:
            if counts[e] != countt.get(e, 0):
                return False
        return True