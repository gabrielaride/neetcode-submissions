class Solution:

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        hash_ = {}
        ans = []

        for i in range(len(strs)):

            word = "".join(sorted(strs[i]))
            
            if word not in hash_.keys():
                hash_[word] = [strs[i]]

            elif word in hash_.keys():
                hash_[word].append(strs[i])
           
           
        for word, anagram in hash_.items():
            ans.append(anagram)

        return ans