n = int(input())
a = list(map(int,input().split()))
vi_tri = []
for i in range(len(a)):
  if a[i] == 7:
    vi_tri.append(i)
  else:
    print("Not found")
    break
print(vi_tri)