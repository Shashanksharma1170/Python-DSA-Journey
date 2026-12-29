# Q14. Write a program to remove blank lines from a file.
# with open("Mergedfile.txt",'r') as f:
#    lines= f.readlines()
# with open("Merge.txt",'w') as f:
#    for line in lines:
#       if line.strip():
#          f.write("lines")
# print("Empty lines removed successfully")


# Q15. Write a program to replace a specific word in a file.
# with open("file.txt",'r') as f:
#    content= f.read()
# content=content.replace("python","Java")
# with open("file.txt",'w') as f:
#     f.write(content)
# print("Replacement Completed")


# Q16. Write a program to reverse the contents of a file.
# with open("file.txt",'r') as f:
#    content= f.read()
# reversed_content=content[::-1]

# with open("file.txt",'w') as f:
#    f.write(reversed_content)


# Q17. Write a program to display the first N lines of a file.
# n=int(input("Enter the number of line"))
# with open("file.txt",'r') as f:
#    for i in range(n):
#        line= f.readline()
#        if not line:
#            break
#        print(line,end="")
