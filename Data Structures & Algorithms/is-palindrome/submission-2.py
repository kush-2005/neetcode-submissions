class Solution:
    def isPalindrome(self, s: str) -> bool:
        palindrome = []

        for char in s:
            if char.isalnum():
                palindrome.append(char.lower())
        palindrome="".join(palindrome)
        
        if palindrome == palindrome[::-1]:
            return True
        else:
            return False
            
        