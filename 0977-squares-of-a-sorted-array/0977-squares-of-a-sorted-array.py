class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        l=0
        r=len(nums)-1
        result=[0]*len(nums)

        pos=len(nums)-1

        while l<=r:
            a=nums[l]
            b=nums[r]

            if (a*a)<=(b*b):
                result[pos]=b*b
                r-=1

            elif (a*a)>(b*b):
                result[pos]=a*a
                l+=1

            pos-=1

        return result


            

            

        
            
        