class Solution:
    def findMin(self, nums: List[int]) -> int:
        '''
        initialize res = nums[0]
        initialize left and right pointers to 0 and end of list
        while l and r do not pass each other ie l <= r
            if nums[l] < nums[r]
                result is min of res and nums[l]
                break
            mid = l + r //2
            res = min of res and mid

            if mid > l
                move left pointer to l +1
            
            else 
                move the right pointer to mid -1
        
        return res
            

        '''
        res = nums[0]
        l,r = 0 ,len(nums) - 1

        while l <= r:
            if nums[l] < nums[r]:
                res = min(res, nums[l])
                break
        
            m = (l + r) // 2
            res = min(res, nums[m])
            if nums[m] >= nums[l]:
                l = m + 1
            else:
                r = m - 1
        return res