class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        first = 0
        last = len(numbers) - 1

        while True:
            num1 = numbers[first]
            num2 = numbers[last]

            if num1 + num2 == target:
                return [first+1, last+1]

            elif num1 + num2 < target:
                first += 1

            else:
                last -= 1
        