# Q1. Find the Largest Element
# arr=list(map(int,input("Enter elements:").split()))
# Largest_Element=max(arr)
# print(Largest_Element)


# Q2. Find the Second Largest Element
# arr=list(map(int,input("Enter element:").split()))
# largest=float("-inf")
# second_largest=float("-inf")
# for num in arr:
#     if num>largest:
#         second_largest=largest
#         largest=num
#     elif num > second_largest and num!=largest:
#         second_largest=num
# print(second_largest)


# Q3. Find the Smallest and Second Smallest Element
# arr=list(map(int,input("Enter the elements:").split()))
# smallest=float("inf")
# second_smallest=float("inf")
# for num in arr:
#     if num<smallest:
#         second_smallest=smallest
#         smallest=num
#     elif num< second_smallest and num!=smallest:
#         second_smallest=num
# print(smallest)
# print(second_smallest)

# smallest_element=min(arr)
# print(smallest_element)



# Q4. Reverse an Array
# arr=list(map(int,input("Enter the numbers:").split()))
# left=0
# right=len(arr)-1
# while left < right:
#     arr[left],arr[right]=arr[right],arr[left]
#     left+=1
#     right-=1
# print(f"Reversed array {arr}")


# Q5. Calculate Sum and Average
# arr=list(map(int,input("Enter the elements:").split()))
# sum=0
# for num in arr:
#     sum+=num
#     avg=sum/len(arr)
# print(sum)
# print(avg)


# Q6. Count Even and Odd Numbers
# arr=list(map(int,input("Enter the elements:").split()))
# even_no=0
# odd_no=0
# for num in arr:
#     if num%2==0:
#         even_no+=1
#     else:
#         odd_no+=1
# print(f"Total even no. are:->{even_no}")
# print(f"Total odd no. are:->{odd_no}")


# Q7. Remove Duplicates from an Array
# arr=list(map(int,input("Enter the element:").split()))
# unique=[]
# for num in arr:
#     if num not in unique:
#         unique.append(num)
# print(f"Array after removing the duplicate {unique}")


# Q8. Move All Zeros to the End
# arr=list(map(int,input("Enter the element:").split()))
# j=0
# for i in range(len(arr)):
#     if arr[i] !=0:
#         arr[i],arr[j]=arr[j],arr[i]
#         j+=1
# print(f"Array after removing zeros {arr}")

