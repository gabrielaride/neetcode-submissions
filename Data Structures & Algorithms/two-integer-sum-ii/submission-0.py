class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:


        pointer1 = 0
        pointer2 = len(numbers) - 1
        ans = []

        while pointer2 > pointer1:

            sum_ = numbers[pointer2] + numbers[pointer1]

            if sum_ == target:
                pointer1 += 1
                pointer2 += 1
                ans.append(pointer1)
                ans.append(pointer2)
                return ans


            elif sum_ > target:
                pointer2 -= 1

            elif sum_ < target:
                pointer1 += 1

        return ans



        