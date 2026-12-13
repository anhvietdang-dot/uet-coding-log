a = list(map(int,input().split()))
for i in a:
  if a[i]<a[i+1] and a[i+1]<a[i+2]:
    print("Tang")
    break
  elif a[i]>a[i+1] and a[i+1]>a[i+2]:
    print("Giam")
    break
  else:
    print("Vo danh")
    break