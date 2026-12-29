class Solution:
    def search(self, nums: List[int], target: int) -> int:
        '''
        initialize left and right pointers
        while left and right do not pass each other
            calculate mid value
            if target equal to middle 
                return middle

            #if the value is in left sorted array
            if nums[l] less or equal to middle:
                if target is less than left most value or target is greater mid

                    l = m+1

                else
                    r = m -1

            else:
                if target < mid and target > nums[r]


        return res
        '''
        l, r = 0, len(nums) - 1       
        while l <= r:
            m = (l + r) // 2
            if target == nums[m]:
                return m
            if nums[l] <= nums[m]:
                if target > nums[m] or target < nums[l]:

                    l = m + 1
                else:
                    r = m - 1
            else:
                if target < nums[m] or target > nums[r]:
                    r = m - 1
                else:
                    l = m + 1
        return -1

