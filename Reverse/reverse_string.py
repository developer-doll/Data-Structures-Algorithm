#For loop - Brute Force

s = "REDIS"

reverse = ""

for i in range(len(s)-1,-1,-1):
    reverse += s[i]

print(reverse)

'''
Time complexity : O(n)
Space complexity : O(n)
'''
#==============================================

#Two Pointers - Optimized solution

s1 = list("DOCKER")

left = 0
right = len(s1) - 1

while left < right:
    s1[left],s1[right] = s1[right],s1[left]

    left += 1
    right -= 1

print("".join(s1))

'''
Time complexity : O(n)
Space complexity : O(1)
'''

'''
Python is case-sensitive 
Madam ---> The 'M' != 'm'
'''
def case(s1):
    l_case = s1.lower()

    left = 0
    right = len(l_case) - 1

    while left < right:
        l_case[left],l_case[right] = l_case[right],l_case[left]

        left += 1
        right -= 1

        return True

    return False

s1 = "Level"
print(case(s1))

'''
Time complexity : O(n)
Space complexity : O(1)
'''
#=================================================

#In-Built

s2 = "FASTAPI"
result = s2[::-1]
print(result)
