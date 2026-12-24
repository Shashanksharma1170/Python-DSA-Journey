Q1. Print numbers from 1 to 10 using a for loop.

for i in range(1,11):
    print(i)

Q2. Print all even numbers between 1 and 50.

for i in range(1,50):
    if i%2==0:
        print(i)


Q3. Print all odd numbers between 1 and 50.

for i in range(1,50):
    if i%2!=0:
        print(i)

Q4. Print numbers from 100 to 1 in reverse order.

for i in range(100,0,-1):
    print(i)

Q5. Print the multiplication table of a given number.

n=int(input("Enter the number"))
for i in range(1,11):
 print(f"{n}*{i}={n*i}")


Q6. Calculate the sum of numbers from 1 to N.

n=int(input("Enter the number"))
sum=0
for i in range(1,n+1):
    sum+=i
print(f"Sum is {sum}")

Q7. Calculate the product (factorial) of a given number N.

n=int(input("Enter the number"))
fact=1
for i in range(n,0,-1):
    fact*=i
print(f"Factorial is {fact}")

Q8. Count how many numbers between 1 and 100 are divisible by 3.

count=0
for i in range(1,100):
    if i%3==0:
     count+=1
print(count)

Q9. Print the squares of numbers from 1 to 20.

for i in range(1,21):
    square=i**2
    print(f"The square is {square}")

Q10. Find the sum of all even numbers from 1 to N.

n=int(input("Enter the number"))
sum=0
for i in range(1,n+1):
    if i%2==0:
        sum+=i
print(sum)

Q11. Find the sum of all odd numbers from 1 to N.

n=int(input("Enter the number"))
sum=0
for i in range(1,n+1):
    if i%2!=0:
        sum+=i
print(sum)


Q12. Count the number of digits in an integer without converting it to a string.

n=int(input("Enter the number"))
count=0
while n >0:
    n=n//10
    count+=1
print(count)
















   