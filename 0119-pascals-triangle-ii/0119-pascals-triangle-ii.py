class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        
        res=[[1]]
        for i in range((rowIndex+1)-1):
            s=[0]+res[-1]+[0]
            p=[]
            for j in range(len(res[-1])+1):
                p.append(s[j]+s[j+1])

            
            res.append(p)

        return res[rowIndex]

        