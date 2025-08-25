from collections import Counter


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        magazine_letters = Counter(magazine)

        for letter in ransomNote:
            if magazine_letters[letter] == 0:
                return False
            magazine_letters[letter] -= 1

        return True


solution = Solution()
assert not solution.canConstruct("a", "b")
assert not solution.canConstruct("aa", "ab")
assert solution.canConstruct("aa", "aab")
