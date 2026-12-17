class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i=0
        n=len(heights)-1
        mid=n/2
        vol=0

        while i<n:
            new_vol=min(heights[i],heights[n])*(n-i)
            if new_vol>vol:
                vol=new_vol
            if heights[i] < heights[n]:
                i += 1
            else:
                n -= 1
        return vol

        