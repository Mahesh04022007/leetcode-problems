class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        num=sorted(nums)
        for i in range(len(num)-1):
            if num[i]==num[i+1]:
                return True
            else:
                i+=1
        return False
            
        