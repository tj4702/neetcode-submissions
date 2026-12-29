class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = defaultdict(list)

        for s in strs:
            curr = ''.join(sorted(s))
            res[curr].append(s)
        
        return [v for k,v in res.items()]

        