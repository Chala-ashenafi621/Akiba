class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        both=list(zip(heights,names))
        both.sort(reverse=True)
        output=[]
        for heights,names in both:
            output.append(names)
        return output
        
