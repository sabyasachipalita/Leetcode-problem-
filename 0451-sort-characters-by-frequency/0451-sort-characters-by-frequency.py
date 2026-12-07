class Solution:
    def frequencySort(self, s: str) -> str:
        d={}
        for i in s:
            d[i]=d.get(i,0)+1



        p=sorted(d.items(),key=lambda x :(x[1]),reverse=True)

        s=''
        for i,j in p:
            s=s+(i*j)


        return s


        