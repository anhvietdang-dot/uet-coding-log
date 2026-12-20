so_dem = []
n = list(map(int,input().split()))
dem = 0
for i in range(len(n)):
  for i in range(i+1, n):
    if n[j]<n[i]:
      dem +=1
  so_dem.append(dem)
print(dem)