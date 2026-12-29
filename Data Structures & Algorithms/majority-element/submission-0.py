class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        count = defaultdict(int)
        target = len(nums)//2

        for x in nums:
            count[x] += 1
            if count[x] > target:
                return x

