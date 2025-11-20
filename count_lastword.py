class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        a = s.split(" ")
        b = a[-1]
        print(len(b))
word = Solution()
print(word.lengthOfLastWord("Hello World"))