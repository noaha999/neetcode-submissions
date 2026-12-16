class Solution:
    def isPalindrome(self, s: str) -> bool:
        o = ''
        for i in s: 
            if i.isalnum():
                o += i.lower()
        return o == o[::-1]