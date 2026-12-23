class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        f={}
        for  num in nums:
            f[num]=f.get(num,0)+1
        fr=sorted(f.items(),key=lambda x:x[1],reverse=True)
        res=[]
        for i in range(k):
            res.append(fr[i][0])
        return res