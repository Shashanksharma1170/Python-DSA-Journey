# Q1. Write a program to create a file and write data into it.
# with open("file.txt","w") as f:
#     f.write("I am Writing")
# print("File written succesfully")


# Q2. Write a program to read the contents of a file.
# with open("file.txt") as f:
#    content= f.read()
#    print(content)


# Q3. Write a program to count the number of lines in a file.
# with open("file.txt",'r') as f:
#     lines=f.readlines()
# print(len(lines))


# Q4. Write a program to count the number of words in a file.
# with open("file.txt",'r') as f:
#     content=f.read()
#     words=content.split()
# print(f"The total number of words is {len(words)}")


# Q5. Write a program to count characters in a file.
# with open("file.txt",'r') as f:
#     content=f.read()
# print(f"Total lenght is {len(content)}")


# Q6. Write a program to count vowels and consonants in a file.
# with open("file.txt",'r') as f:
#    content= f.read().lower()
# vowel=0
# consonant=0
# for char in content:
#    if char.isalpha():
#       if char in 'aeiou':
#          vowel+=1
#       else:
#          consonant+=1
# print(f"The vowels is {vowel}")
# print(f"The consonant is {consonant}")


# Q7. Write a program to count uppercase and lowercase letters.
# with open("file.txt",'r') as f:
#     content=f.read()
# upper=0
# lower=0
# for char in content:
#     if char.isupper():
#         upper+=1
#     else:
#         lower+=1
# print(f"The lower character is {lower}")
# print(f"The upper character is {upper}")


# Q8. Write a program to find the longest word in a file.
# with open("file.txt",'r') as f:
#     content=f.read().split()
# longest=max(content,key=len)
# print(f"Longest word is {longest}")
# print(f"Longest word is {len(longest)}")


# Q9. Write a program to find the frequency of each word.
# from collections import Counter
# with open("file.txt",'r') as f:
#     content=f.read().lower()
#     words=content.split()
# frequency=Counter(words)
# for word,count in frequency.items():
#     print(f"{word}:{count}")


# Q10. Write a program to search for a specific word in a file.
# n=input("Enter the number to be searched:-")
# with open("file.txt",'r') as f:
#     content=f.read().lower()
#     words=content.split()
# if n.lower() in words:
#     print("Word found")
# else:
#     print("No word Found")


# Q11. Write a program to copy contents from one file to another.
# with open("file.txt",'r') as f:
#     content=f.read()

# with open("copiedfile.txt",'w') as copied:
#     copiedfile=copied.write(content)

# print(copiedfile)


# Q12. Write a program to merge two files into a third file.
# with open("file.txt",'r') as f1:
#     data1=f1.read()
# with open("file.txt",'r') as f2:
#     data2=f2.read()

# with open("Mergedfile.txt",'w') as f3:
#     data3=f3.write(data1 + "\n" + data2)

# print(data3)


# Q13. Write a program to append data to an existing file.
# with open("file.txt",'a') as f1:
#     data1=f1.write("\n My faviourate language is python")