class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        res=[]
        freq={}
        nums.sort()
        for num in nums:
            freq[num]=freq.get(num,0)+1
        arr = sorted(freq, key=freq.get, reverse=True)

        return arr[:k]
        
        
        