class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # hashmap approach
        hash_map_s={}
        hash_map_t={}

        for e in s:
            if e not in hash_map_s:
                hash_map_s[e]=1
            else:
                hash_map_s[e]+=1
        for e in t:
            if e not in hash_map_t:
                hash_map_t[e]=1
            else:
                hash_map_t[e]+=1
        return hash_map_s==hash_map_t    
