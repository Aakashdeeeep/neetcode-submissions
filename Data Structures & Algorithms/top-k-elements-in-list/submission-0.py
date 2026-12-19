class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        for num in nums:
            dic[num] = dic.get(num,0) + 1
        lit = []
        for i in range(k):
            lit.append(max(dic,key=dic.get))
            dic.pop(max(dic,key=dic.get))
        return lit
        
        

        