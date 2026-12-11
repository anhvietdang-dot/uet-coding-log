a = list(map(int,input().split()))
kq = []
for x in a:
  if x not in kq:
    kq.append(x)
print(kq)