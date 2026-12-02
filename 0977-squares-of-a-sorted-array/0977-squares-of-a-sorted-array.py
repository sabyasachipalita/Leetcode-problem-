class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        l=0
        r=[0]*len(nums)
        h=len(nums)-1

        pos=len(nums)-1

        while l<=h:
            if (nums[h]*nums[h])>(nums[l])*(nums[l]):
                r[pos]=nums[h]*nums[h]
                h-=1

            elif (nums[l])*(nums[l])>=nums[h]*nums[h]:
                r[pos]=nums[l]*nums[l]
                l+=1
            pos-=1

        return r

            





       


        


        

        
     

        
        
   


        
      

     
        
        