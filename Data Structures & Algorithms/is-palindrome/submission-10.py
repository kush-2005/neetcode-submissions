class Solution:
    def isPalindrome(self, s: str) -> bool:
        palindrome = []

        for char in s:
            if char.isalnum():
                palindrome.append(char.lower())

        palindrome = "".join(palindrome)

        left = 0
        right = len(palindrome) - 1

        while left < right:
            if palindrome[left] != palindrome[right]:
                return False

            left += 1
            right -= 1

        return True