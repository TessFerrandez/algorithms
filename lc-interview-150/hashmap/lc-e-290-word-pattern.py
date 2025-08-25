class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        letters = list(pattern)

        if len(words) != len(letters):
            return False

        mapping = {}
        used = set()

        for letter, word in zip(letters, words):
            if letter not in mapping:
                if word in used:
                    return False
                mapping[letter] = word
                used.add(word)
            else:
                if mapping[letter] != word:
                    return False
                
        return True


solution = Solution()
assert solution.wordPattern("abba", "dog cat cat dog")
assert not solution.wordPattern("abba", "dog cat cat fish")
assert not solution.wordPattern("aaaa", "dog cat cat dog")
assert not solution.wordPattern("abba", "dog dog dog dog")
assert not solution.wordPattern("abc", "dog cat dog")
