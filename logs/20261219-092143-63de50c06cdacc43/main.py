n = map(int,input().split())
dem = {}
for i in n:
  if i in dem:
    dem[i]+=1
  else:
    dem[i]=1
xoa = 0
for i in dem:
  if dem[i] > i:
    xoa += dem[i]- i
  elif dem[i] < i:
    xoa += dem[i]
print(xoa)