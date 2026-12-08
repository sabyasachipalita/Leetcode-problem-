class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        d={}
        ans=0
        for i in str(n):
            d[i]=d.get(i,0)+1    
                   
        
        for k in d:
            ans=ans+(int(k)*int(d[k]))


        return ans 

        

        

        