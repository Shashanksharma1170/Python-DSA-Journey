 Q1. Find the Largest Element and Second largest element
arr=list(map(int,input("Enter the element:").split()))
largest=float("-inf")
second_largest=float("-inf")
for num in arr:
    if num > largest:
        second_largest=largest
        largest=num
    elif num > second_largest and num !=largest:
        second_largest=num
print(f"The Second Largest number is {second_largest}")
print(f"The Largest number is {largest}")



Q2. Find the smallest and second smallest Element
arr=list(map(int,input("Enter the element of array:->").split()))
smallest=float("inf")
second_smallest=float("inf")
for num in arr:
    if num<smallest:
        second_smallest=smallest
        smallest=num
    elif num < second_smallest and num !=smallest:
        second_smallest=num
print(f"The Second smallest number is {second_smallest}")
print(f"The smallest number is {smallest}")


Q3.Reverse an array
arr=list(map(int,input("Enter the elements of array:-").split()))
left=0
right=len(arr)-1
while left < right:
    arr[left],arr[right]=arr[right],arr[left]
    left+=1
    right-=1
print(f"Reversed Array is {arr}")

Q4.Remove duplicates from an array and also tell the duplicate element of an array
arr=list(map(int,input("ENter the element of an array:->").split()))
unique=[]
repeated=[]
for num in arr:
    if num in unique:
        repeated.append(num)
    if num not in unique:
        unique.append(num)
print(unique)
print(repeated)


Q5.Move all zeros to the end
arr=list(map(int,input("Enter the elements of array:->").split()))
j=0
for i in range(len(arr)):
    if arr[i] !=0:
     arr[i],arr[j]=arr[j],arr[i]
     j+=1
print(f"Array after removing zeros {arr}")


Q6.Find the Missing number
arr=list(map(int,input("Enter the element for array").split()))
n=len(arr)+1
expected_sum=n*(n+1)//2
real_sum=sum(arr)
Missing_number=expected_sum-real_sum
print(f"The missing number is {Missing_number}")

Q7.Rotate the array by k'th position
arr=list(map(int,input("ENter the element of an array:->").split()))
k=int(input("Enter the rotation point"))
k=k%len(arr)
arr=arr[-k:]+arr[:-k]
print(f"The rotated array is {arr}")
