a = list(map(int,input().split()))
b = list(map(int,input().split()))
g = []
for i in a:
  for j in b:
    if i == j and i not in g:
      g.append(i)
print(g)
      
      