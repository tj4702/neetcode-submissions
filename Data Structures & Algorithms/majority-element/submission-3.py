class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        target = len(nums)//2
        nums.sort()
        count = defaultdict(int)

        for n in nums:
            count[n] +=1
            if count[n] > target:
                return n
        

