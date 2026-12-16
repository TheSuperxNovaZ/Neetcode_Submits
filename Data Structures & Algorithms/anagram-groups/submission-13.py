class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        store = {}
        for st in strs:
            key = ''.join(sorted(st))
            if key not in store:
                store[key]=[]
            store[key].append(st)
        return list(store.values())
            