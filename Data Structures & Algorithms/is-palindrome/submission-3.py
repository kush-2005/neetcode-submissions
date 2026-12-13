class Solution:
    def isPalindrome(self, s: str) -> bool:
        palindrome = []

        for char in s:
            if char.isalnum():
                palindrome.append(char.lower())
        palindrome="".join(palindrome)
        
        return palindrome == palindrome[::-1]
            
        