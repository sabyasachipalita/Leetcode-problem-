class Solution:
    def replaceDigits(self, s: str) -> str:
        p=list(s)
        for i in range(1,len(p),2):
            p[i]=chr(ord(p[i-1])+int(p[i]))



        return ''.join(p)



        