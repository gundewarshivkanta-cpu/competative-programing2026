n=int(input())
numbers=[]
for i in range(n):
    num=int(input())
    numbers.append((num))
numbers.sort()
if n%2==0:
    result=numbers[n//2-1]+numbers[n//2]
    # print(n//2-1,n//2)
    print(result//2)
else:    print(numbers[n//2])