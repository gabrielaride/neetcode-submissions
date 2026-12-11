class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        pointer1 = 0
        pointer2 = 0

        text = ""

        while pointer1 < len(word1) or pointer2 < len(word2):

            lw1 = word1[pointer1] if pointer1 < len(word1) else ""
            lw2 = word2[pointer2] if pointer2 < len(word2) else ""

            text += lw1 + lw2

            if pointer1 < len(word1):
                pointer1 += 1
            
            if pointer2 < len(word2):
                pointer2 += 1

        return text
        