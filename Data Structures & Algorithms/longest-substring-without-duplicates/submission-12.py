'''
longest subarray without duplicate chars len
subring is contiguous sequence of characters within a string
make a set
left and right again

if right in set
pop left until its gone



'''




class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        l = 0
        longest = 0;
        for r in range(len(s)):
            
            if s[r] not in window:
                window.add(s[r])
            else:
                while s[r] in window:
                    window.remove(s[l])
                    l+=1
                window.add(s[r])
            longest = max(longest,len(window))

        return longest
                
            