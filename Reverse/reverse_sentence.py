#for loop - Brute Force

s = "I will become an AI Engingeer"

reverse = ""

w = s.split()

for i in range(len(w)-1,-1,-1):
    reverse += w[i] + " "
print(reverse)

'''
Time Complexity - O(n^2)
Space Complexity - O(n)
'''

#Two pointers - Optimized solution
w = "I will become an AI Engingeer"

s1 = w.split()

left = 0
right = len(s1) - 1

while left < right:
    s1[left],s1[right] = s1[right],s1[left]

    left += 1
    right -= 1

print(" ".join(s1))

'''
Time Complexity - O(n)
Space Complexity - O(n)
'''