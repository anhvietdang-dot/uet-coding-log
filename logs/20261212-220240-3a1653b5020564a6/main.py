a = tuple(map(int,input().split()))
c = []
l = []
for i in a:
  if i % 2 == 0:
    c.append(i)
  else:
    l.append(i)
print(tuple(c))
print(tuple(l))