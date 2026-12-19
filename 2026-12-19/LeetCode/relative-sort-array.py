class Solution(object):
    def relativeSortArray(self, arr1, arr2):
        arr1.sort()
        out_put=[]
        for i in arr2:
            for x in arr1:
                if i==x:
                    out_put.append(x)
        for y in arr1:
            if y not in arr2:
                out_put.append(y)
        return out_put