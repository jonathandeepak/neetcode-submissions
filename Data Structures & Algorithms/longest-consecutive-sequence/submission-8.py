class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # '''
        # count = 0
        # sort nums array

        # for loop over list
        #     if i -  (i - 1) == 1
        #         increase count
        #     else continue
        
        # return count
        
        # '''
        # count = 0
        # nums.sort()
        # for i in range(len(nums)):
        #     if i == 0:
        #         count +=1
        #         continue


        #     elif nums[i] - nums[i - 1] == 1:
        #         count += 1
            

        #     else: 
        #         continue
        # return count

        numSet = set(nums)
        longest = 0

        for n in nums:
            if (n - 1) not in numSet:
                length = 0
                while (n + length) in numSet:
                    length += 1
                longest = max(length, longest)
        
        return longest
        