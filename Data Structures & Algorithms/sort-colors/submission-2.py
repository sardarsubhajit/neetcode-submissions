class Solution:
    @staticmethod
    def mergeSort(nums, lb, ub):
        if lb < ub:
            mid = (lb+ub) // 2
            Solution.mergeSort(nums, lb, mid)
            Solution.mergeSort(nums, mid+1, ub)
            Solution.merge(nums, lb, mid, ub)
   
    @staticmethod
    def merge(nums, lb, mid, ub):
        temp = []
        i, j, k = lb, mid+1, lb


        while i <= mid and j <= ub:
            if nums[i] <= nums[j]:
                temp.append(nums[i])
                i += 1
            else:
                temp.append(nums[j])
                j += 1
       
        if i <= mid:
            temp.extend(nums[i:mid+1])
        if j <= ub:
            temp.extend(nums[j:ub+1])


        for i in range(lb, ub+1):
            nums[i] = temp[i-lb]


    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if not nums:
            return None
        Solution.mergeSort(nums, 0, len(nums)-1)
        