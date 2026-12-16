class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lst = list(s)
        l = 0 
        r = 0 
        n = len(s)
        ans = []
        if len(set(lst)) == len(lst):
            return len(set(lst))
        while r<n:
            if len(lst[l:r]) == len(set(lst[l:r])):
                ans.append(len(lst[l:r]))
                r+=1
            else:
                l+=1
        return max(ans)
        