class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d={}
        for j in strs:
            p=''.join(sorted(j)) 
            if p not in d:
                d[p]=[]

            d[p].append(j)


        return list(d.values())


            

        