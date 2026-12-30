class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        hashmap = {}
        for string in strs:
            key = "".join(sorted(string))
            if key not in hashmap:
                hashmap[key] = [string]
            else:
                hashmap[key].append(string)
        return [v for v in hashmap.values()]