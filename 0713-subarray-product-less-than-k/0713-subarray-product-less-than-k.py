class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:


        if k<=1:
            return 0
        else:

            c=0
            l=0
            pro=1
            for r in range(len(nums)):
                pro=pro*nums[r]


                while pro>=k:
                 pro=pro//nums[l]

                 l+=1



            

                c=c+(r-l+1) 

            return c




       
        