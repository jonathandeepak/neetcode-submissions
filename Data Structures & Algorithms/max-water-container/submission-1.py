class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # ans = 0
        # l,r = 0, len(heights) -1 
        # for l in range(len(heights)):
        #     for r in range(len(heights)):
        #         area = (l - r) * min(heights[l], heights[r])
        #         if ans < area:
        #             ans = area
        
        # return ans
        ans = 0
        l,r = 0, len(heights) - 1
        while l < r:
            area = (r -l) * min(heights[l], heights[r])
            ans = max(ans, area)
            if heights[l] < heights[r]:
                l +=1 
            else:
                r -= 1
        return ans
        