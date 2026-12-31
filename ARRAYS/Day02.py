# Q9. Find the Missing Number
# arr=list(map(int,input("Enter the elements").split()))
# n=len(arr)+1
# expected_sum=n*(n+1)//2
# actual_sum=sum(arr)
# missing_number=expected_sum-actual_sum
# print(f"The missing number is {missing_number}")


# Q10. Find All Duplicate Elements
# arr=list(map(int,input("Enter the elements:").split()))
# duplicate=[]
# for num in arr:
#     if arr.count(num) >1 and num not in duplicate:
#         duplicate.append(num)
# print(f"Array after removing the duplicate element {duplicate}")


# Q11. Rotate Array by K Positions
# arr=list(map(int,input("Enter the elements:").split()))
# Rotation_point=int(input("Enter the rotating point:"))
# Rotation_point=Rotation_point % len(arr)
# arr=arr[-Rotation_point:]+arr[:-Rotation_point]
# print(f"Rotated Array {arr}")


# # Q12. Merge Two Sorted Arrays
# arr1=list(map(int,input("Enter the element of array1:-").split()))
# arr2=list(map(int,input("Enter the element of array2:-").split()))

# APPROACH1-->USING SORT()
# merged_array=arr1+arr2
# merged_array.sort()
# print(merged_array)

# APPROACH2-->WITHOUT USING SORT
# merged=[]
# i=0
# j=0
# while i <len(arr1) and j<len(arr2):
#     if arr1[i]<arr2[j]:
#         merged.append(arr1[i])
#         i+=1
#     else:
#         merged.append(arr2[j])
#         j+=1

# while i < len(arr1):
#     merged.append(arr1[i])
#     i+=1

# while j < len(arr2):
#     merged.append(arr2[j])
#     j+=1
# print(f"The merged array is {merged}")
