# Print the sum of the first 10 natural nos using loops 
sum= 0
for i in range (1,11):
    sum=sum+i
    print(sum)
#Find the largest digit in a number.
num=int(input("Enter a number: "))
large_digit=0
for i in str(num):
    digit=int(i)
    if digit>large_digit:
        large_digit=digit
print("The largest digit in the number is:", large_digit)

