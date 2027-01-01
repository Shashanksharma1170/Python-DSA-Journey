# Q16. Best Time to Buy and Sell Stock

# Find the maximum profit possible by buying once and selling later.

# prices=list(map(int,input("Enter the price of stocks").split()))
# min_price=prices[0]
# max_profit=0
# for price in prices:
#     if price < min_price:
#         min_price=price
#     profit=price-min_price

#     if profit>max_profit:
#         max_profit=profit

# print(max_profit)

# Q14. Find the Union of Two Arrays
# APPROACH 1:->>


# arr1=list(map(int,input("Enter the element of array1").split()))
# arr2=list(map(int,input("Enter the element of array2").split()))
# union=[]
# for num in arr1:
#     union.append(num)
# for num in arr2:
#     if num not in union:
#         union.append(num)
# print(union)

# APPROACH 2:->>

# arr1=list(map(int,input("Enter the element of array1").split()))
# arr2=list(map(int,input("Enter the element of array2").split()))
# result=set(arr1) | set(arr2)
# print(list(result))



# Q13. Find the Intersection of Two Arrays
# APPROACH 1:->>


# arr1=list(map(int,input("Enter the element of array1").split()))
# arr2=list(map(int,input("Enter the element of array2").split()))
# intersection=[]

# for num in arr1:
#     if num in arr2:
#         if num not in intersection:
#             intersection.append(num)
# print(intersection)



# APPROACH 2:->>
# arr1=list(map(int,input("Enter the element of array1").split()))
# arr2=list(map(int,input("Enter the element of array2").split()))

# intersection=set(arr1) & set(arr2)
# print(list(intersection))


# Q15. Two Sum Problem

# Find indices of two elements whose sum equals the target.
# arr=list(map(int,input("Enter the elements:").split()))
# target=int(input("Enter the target."))
# seen={}

# for i in range(len(arr)):
#     complement=target-arr[i]

#     if complement in seen:
#         print([seen[complement],i])
#         break

#     seen[arr[i]]=i