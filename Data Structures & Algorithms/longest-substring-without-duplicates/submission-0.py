class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:    
        
        start = 0 
        cache = set()
        max_len = 0 

        for end in range(len(s)):

            while s[end] in cache:
                cache.remove(s[start])
                start+=1

            cache.add(s[end])
            max_len = max(max_len,end-start+1)
        return max_len