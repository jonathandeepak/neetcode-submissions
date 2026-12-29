class Solution:
    def maxArea(self, heights: List[int]) -> int:
        ans = []
        l,r = 0, len(heights) -1 
        for i, a in enumerate(heights):
            for j , b in enumerate(heights):
                temp = (j - i) * min(a,b)
                ans.append(temp)
        
        return max(ans)

            
        