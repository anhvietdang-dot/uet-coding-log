a = list(map(int,input().split()))
for i in a:
  if a[1]<a[2]<a[3]:
    print("Tang")
    break
  elif a[1]>a[2]>a[3]:
    print("Giam")
    break
  else:
    print("Vo danh")
    break