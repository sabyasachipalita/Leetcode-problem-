class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        curr=0
        p=[0]

        for i in gain:
            curr=curr+i
            p.append(curr)

        return max(p)

        
        
           
     


            
               



        