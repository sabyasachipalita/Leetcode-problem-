class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={}
        for i in range(len(nums)):
            d[nums[i]]=i


        for a,b in operations:
            index=d[a]
            nums[d[a]]=b
            d[b]=index
            del d[a]

        return nums
        



       




        