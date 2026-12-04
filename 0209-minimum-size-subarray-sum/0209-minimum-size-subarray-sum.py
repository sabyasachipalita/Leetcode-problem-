class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        l=0
        curr_sum=0
        min_val=float('inf')
        for r in range(len(nums)):
            curr_sum=curr_sum+nums[r]

            while curr_sum>=target:
                min_val=min(min_val,r-l+1)
                curr_sum-=nums[l]
                l+=1

        return min_val if min_val!=float('inf')  else 0
          
            

            




              
        