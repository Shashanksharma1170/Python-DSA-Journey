arr=list(map(int,input("Enter the elements:").split()))
duplicate=[]
for num in arr:
    if arr.count(num) >1 and num not in duplicate:
        duplicate.append(num)
print(f"Array after removing the duplicate element {duplicate}")