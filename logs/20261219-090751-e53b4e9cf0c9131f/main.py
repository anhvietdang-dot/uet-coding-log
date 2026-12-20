n = map(int,input().split())
dem = {}
for i in n:
  if n in dem:
    dem[i]+=1
  else:
    dem[i]=1
dai_nhat = 0
tong = 0
for i in dem:
  if i+1 in dem:
    tong = dem[i]+dem[i+1]
  if tong > dai_nhat:  
    dai_nhat = tong
print(dai_nhat)