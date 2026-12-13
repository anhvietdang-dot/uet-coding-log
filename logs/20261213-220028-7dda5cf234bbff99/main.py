a = list(map(int,input().split()))
for i in a:
  if a[1]<a[2]<a[3]:
    print("Giam")
  elif a[1]>a[2]>a[3]:
    print("Tang")
  else:
    print("Vo danh")