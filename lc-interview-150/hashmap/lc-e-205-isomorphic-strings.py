class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        used = set()
        mapping = {}

        for s_letter, t_letter in zip(list(s), list(t)):
            if s_letter not in mapping:
                if t_letter in used:
                    return False
                mapping[s_letter] = t_letter
                used.add(t_letter)
            else:
                if mapping[s_letter] != t_letter:
                    return False

        return True


solution = Solution()
assert solution.isIsomorphic("egg", "add")
assert not solution.isIsomorphic("foo", "bar")
assert solution.isIsomorphic("paper", "title")
assert not solution.isIsomorphic("ab", "aa")
assert not solution.isIsomorphic("aa", "ab")
