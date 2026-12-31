
class Solution:
    def isPalindrome(self, s: str) -> bool:

        l = 0
        r = len(s) - 1 # remember lists are 0-indexed

        while l < r:
            while l < r and not s[l].isalnum(): # pinch forward, skip non-alphanumerics
                l += 1
            while l < r and not s[r].isalnum(): # pinch backward, skip non-alphanumerics
                r -= 1

            if s[l].lower() != s[r].lower():
                return False

            l += 1
            r -= 1
            
        return True
