


Q13. Calculate the sum of digits of a given number.

n=int(input("Enter the number"))
sum=0
while n>0:
    rem=n%10
    sum+=rem
    n=n//10
print(sum)

Q14. Reverse a given integer using a loop.

n=int(input("Enter the number"))
reverse=0
while n >0:
    digit=n%10
    reverse=reverse*10+digit
    n=n//10
print(reverse)

Q15. Check whether a number is prime or not.

n=int(input("Enter the number"))
if n<=1:
    print(f"{n} not a prime number")

else:
 for i in range(2,n):
    if n%i==0:
        print(f"{n} not a prime number")
        break
 else:
    print(f"{n} is a prime number")

Q16. Print all prime numbers between 1 and N.

n=int(input("Enter the number"))
for num in range(2,n+1):
    count=0
    for i in range(2,num):
        if num%i==0:
            count+=1
    if count==0:
     print(f"{num}")

Q17. Check whether a number is a palindrome.

n=int(input("Enter the number"))
orignal=n
reverse=0
while n>0:
    digit=n%10
    reverse=reverse*10+digit
    n=n//10
if orignal==reverse:
    print(f"{orignal} is palindrome number")
else:
    print(f"{orignal} is not palindrome number")


Q18. Print the Fibonacci series up to N terms.

n=int(input("Enter the number"))
a=0
b=1
count=0
while count<n:
    print(a)
    c=a+b
    a=b
    b=c
    count+=1




    




















   