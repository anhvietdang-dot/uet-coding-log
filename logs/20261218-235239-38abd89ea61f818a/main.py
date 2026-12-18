n = int(input())
a = list(map(int,input().split()))
vi_tri = []
for i in range(len(a)-1, -1, -1):
  if a[i] == 7:
    vi_tri.append(i)
if vi_tri:
  print(*tuple(vi_tri))
else:
  print("Not found")