class Solution:
    def findShortestSubArray(self, nums: list[int]) -> int:
        d={}
        first={}
        last={}
        l=len(nums)

        for i,j in enumerate(nums):
            if j not in first:
                first[j]=i

            last[j]=i
            d[j]=d.get(j,0)+1

        p=max(d.values())




        for k,v in d.items():
            if p==v:
                l=min(l,last[k]-first[k]+1)

        return l


        




        

       
        



            



    

        



        

        