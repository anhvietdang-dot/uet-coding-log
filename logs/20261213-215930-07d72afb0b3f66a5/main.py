a = list(map(int,input().split()))
for i in a:
  if a[i]<a[i]+1<a[i]+2:
    print("Giam")
  elif a[i]>a[i]+1>a[i]+2:
    print("Tang")
  else:
    print("Vo danh")