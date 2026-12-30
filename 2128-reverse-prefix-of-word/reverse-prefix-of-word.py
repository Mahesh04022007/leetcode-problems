class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        x=len(word)
        for i in range(x):
            if word[i]==ch:
                return word[0:i+1][::-1]+ word[i+1:x]
        else:
            return word
            

        