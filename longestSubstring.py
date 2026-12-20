
def lengthOfLongestSubstring(s):
    my_dict = {}
    left = 0
    maxi = 0
    n = len(s)

    for right in range(n):

        if s[right] in my_dict:
            left = max(left, my_dict[s[right]] + 1)

        maxi = max(maxi, right - left + 1)

        my_dict[s[right]] = right

    return maxi


# Take input from user
s = input("Enter a string: ")

# Call the function
result = lengthOfLongestSubstring(s)

# Print the answer
print("Longest substring length:", result)
