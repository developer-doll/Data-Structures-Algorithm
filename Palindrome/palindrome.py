#For loop
p = "MADAM"

reverse = ""

for ch in p:
    reverse += ch 

# print(reverse)

if p == reverse:
    print("true")
else:
    print("false")

'''
Time complexity : O(n^2)
Space complexity : O(n)
'''



#Two Pointers - Optimized solution 
p1 = list("MALAYALAM")

left = 0
right = len(p1) -1 

while left < right:
    if p1[left] != p1[right]:

        left += 1
        right -= 1

        print("Not a Palindrome")
        break

    else:
        print("Palindrome")
        break

'''
Python is case-sensitive 
Level ---> The 'L' != 'l'
'''
def case(s1):
    s1 = s1.lower()

    left = 0
    right = len(s1) - 1

    while left < right:
        s1[left],s1[right] = s1[right],s1[left]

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

