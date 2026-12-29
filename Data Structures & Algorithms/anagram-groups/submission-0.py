class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)
        for i in strs:
            sortedstr = ''.join(sorted(i))
            
            hashmap[sortedstr].append(i)
        return list(hashmap.values())

        
        