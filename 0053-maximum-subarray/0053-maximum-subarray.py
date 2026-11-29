class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_ele=nums[0]  
        res=nums[0]  

        for i in nums[1:]:
            max_ele=max(i,max_ele+i)
            res=max(res,max_ele)


        return res

        