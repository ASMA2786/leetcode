class Solution(object):
    def findDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        freq={}
        for num in nums:
            freq[num]=freq.get(num,0)+1
        for ele in freq:
            if freq[ele]>=2:
                return ele