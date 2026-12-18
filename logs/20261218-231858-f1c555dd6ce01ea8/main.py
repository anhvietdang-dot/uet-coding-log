a = list(map(int,input().split()))
x = int(input())
cap = 0
for i in range(len(a)):
  for j in range(i+1, len(a)):
    if i+j ==x:
      cap +=1
      return i
print(cap)
      