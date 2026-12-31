class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:

        freq = defaultdict(int)

        target = math.floor(len(nums)/3)

        for num in nums:
            freq[num] +=1

        return [k for k,v in freq.items() if v > target]
        