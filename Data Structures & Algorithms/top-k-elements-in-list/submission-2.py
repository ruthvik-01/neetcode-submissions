class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        result=[]
        for i in nums:
            count[i]=count.get(i,0)+1
        def key_value(item):
            return item[1]
        sorted_count=sorted(count.items(),key=key_value,reverse=True)
        for key,value in sorted_count[:k]:
            result.append(key)
        return result

            
