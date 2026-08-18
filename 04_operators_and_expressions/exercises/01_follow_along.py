apples = 10
friends = 3

# If I share my apples equally, how many does each friend get?
# (We can't cut apples in this scenario, so we use integer division)
apples_per_friend = apples // friends
print("Each gets:", apples_per_friend)

# How many apples are left over for me?
leftover = apples % friends
print("Leftover:", leftover)

# TASK: Run this code. Then change apples to 14 and see what happens.
