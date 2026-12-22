class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for i in range(len(nums)):
            d[target - nums[i]] = i

        print(d)

        for i in range(len(nums)):
            if nums[i] in d.keys():
                if d[nums[i]] == i:
                    continue
                return [i, d[nums[i]]]

        return [-1, -1]
