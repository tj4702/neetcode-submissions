class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        from collections import Counter

        count = Counter(nums)
        target = len(nums)//2
        
        for k, v in count.items():
            if v > target :
                return k
