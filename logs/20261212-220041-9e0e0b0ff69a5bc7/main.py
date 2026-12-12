a = tuple(map(int,input().split()))
c = []
l = []
for i in a:
  if i % 2 == 0:
    i.append(c)
  else:
    i.append(l)
print(c)
print(l)