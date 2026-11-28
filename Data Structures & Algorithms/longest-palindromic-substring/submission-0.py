class Solution:
    def longestPalindrome(self, s: str) -> str:
        result = ""
        max_length = 0

        for i in range(len(s)):
            # Odd-length palindrome
            left, right = i, i
            while left >= 0 and right < len(s) and s[left] == s[right]:
                length = right - left + 1

                if length > max_length:
                    max_length = length
                    result = s[left:right + 1]

                left -= 1
                right += 1

            # Even-length palindrome
            left, right = i, i + 1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                length = right - left + 1

                if length > max_length:
                    max_length = length
                    result = s[left:right + 1]

                left -= 1
                right += 1

        return result