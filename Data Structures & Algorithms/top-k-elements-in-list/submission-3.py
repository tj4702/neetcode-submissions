class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq  = defaultdict(int)

        for n in nums:
            freq[n] +=1

        res = [k for k,v in sorted(freq.items(),  key = lambda x : -x[1])]


        return res[:k]
        