class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap={} # Hashmap to store keys:vals
        # Sort each word in list to create keys
        for word in strs:
            key=''.join(sorted(word))  # sorted function sorts the characters and puts each char into a list then joins into a single string as key

            # Check if key is already in hashmap

            if key not in hashmap: # if not then put key there and create empty list
                hashmap[key]=[] 
            hashmap[key].append(word) # if already there then put word in the group

        return list(hashmap.values())


        