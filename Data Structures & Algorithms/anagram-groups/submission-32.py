class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        h = {}

        for s in strs:
            c = [0]*26
            for char in s:
                c[ord(char) - ord('a')] += 1
            key = tuple(c)
            if key in h:
                h[key].append(s)
            else:
                h[key] = [s]
        
        return [val for val in h.values()]