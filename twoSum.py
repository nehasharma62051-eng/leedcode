
def twoSum(nums, target):
    hashmap = {}

    for i in range(len(nums)):
        remaining = target - nums[i]

        if remaining in hashmap:
            return [hashmap[remaining], i]

        hashmap[nums[i]] = i



nums = [2, 7, 11, 15]
target = 9


result = twoSum(nums, target)

print("Output:", result)
