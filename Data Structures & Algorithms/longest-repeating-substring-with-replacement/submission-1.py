class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        max_frequency = 0
        max_length = 0

        for right in range(len(s)):
            char = s[right]

            count[char] = count.get(char, 0) + 1

            max_frequency = max(max_frequency, count[char])

            window_length = right - left + 1

            replacements = window_length - max_frequency

            if replacements > k:
                count[s[left]] -= 1
                left += 1

            max_length = max(max_length, right - left + 1)

        return max_length
        