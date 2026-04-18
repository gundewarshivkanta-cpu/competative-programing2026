m,n=map(int,input().split())
while True:
    dividedby0=[]
    dividedby1=[]
    dividedby2=[]
    if n==0:
        break
    numbers=[]
    for i in range(n):
        num=int(input())
        numbers.append(num)
    numbers.sort()
    for i in numbers:
        if i%3==0:
            dividedby0.append(i)
        elif i%3==1:
            dividedby1.append(i)
        else:
            dividedby2.append(i)
    for i in dividedby0:
        print(i)
    for i in dividedby1:
        print(i)
    for i in dividedby2:
        print(i)
