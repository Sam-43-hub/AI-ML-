nums = [4,21,44,64,23,65,75,35,34,75,32,8,24,67,5,10,15,1,20,19]
maxNum = nums[0]
i = 0
for i in range(20):
    if nums[i]> maxNum:
        maxNum = nums[i]

print("maximum is : ", maxNum)
minNum = nums[0]
i = 0

for i in range(20):
    if nums[i]< minNum:
        minNum = nums[i]

print("minimum is : ", minNum)

sum = 0
for i in range(20):
    sum = sum+ nums[i]

print("average is : ", sum/20)



    
