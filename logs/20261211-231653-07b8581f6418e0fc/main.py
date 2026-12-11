a = list(map(int,input().split()))
so_lan = 0
t =()
for x in a:
  if a.count(x) > so_lan:
    so_lan = a.count(x)
for x in a:
  if a.count(x) == so_lan and x not in t:
    t = t + (x,)
t = tuple(sorted(t))
print(t[0])
